# -*- coding: utf-8 -*-
"""Troca o menu lateral antigo pelo atual nos prints já existentes, sem recapturar a tela.
O menu vem de capturas reais (capturar_menu.js). Mantém a logo do topo, o escurecimento e as janelas abertas por cima.
Lê sempre o print original do commit BASE, então pode ser executado de novo.

Uso: python trocar_menu_prints.py <pasta_menus> [Rotina,Rotina]
"""
import io
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "3084fc5"  # último commit com os prints do menu antigo
FUNDO = 51        # cor de fundo do menu (51,51,51)
AZUL = (35, 58, 89)  # fundo do menu do profissional

# rotina -> [(regex do arquivo, item ativo no menu)]; o que não casar fica sem item ativo
ESTADOS = {
    "Cadastro-de-Especialidades": [("^03", "prontuario")],
    "Cadastro-de-Servicos": [("^0[2467]-", "contrato")],
    "Checkin": [("^08", "receber")],
    "Cobranca-de-Paciente": [("^09", "receber")],
    "Conta-Financeira": [("^0[579]", "receber"), ("^21-", "fluxo"), ("^22", "movimentos"), ("^26", "pagar")],
    "Contrato-D4Sign": [("^0[1234578]", "contrato"), ("^06", "receber")],
    "Liquidacao-Financeira-Cheque-e-Cartao": [
        ("^(0[2345]|14|15|19|20)", "receber"), ("^(06|07|09|10|12|13|22|23|24)", "cheques"),
        ("^(08|16|17|18|25)", "liquidacoes"), ("^11", "movimentos"), ("^21", "pagar"), ("^26", "fluxo")],
    "Manual-Base-ClinSis": [
        ("^a01", "inicio"), ("^a02", "configuracoes"), ("^b0[01456]", "agenda"), ("^c01-", "clinica"), ("^c02", "setores"),
        ("^c0[45]", "profissionais"), ("^c0[67]", "pacientes"), ("^c08(-|c)", "operadoras"), ("^c(08|09|1)", "acessos"),
        ("^(d15|f01)", "relatorios"), ("^f02", "atendimento"), ("^f03", "prontuario"), ("^f04", "pagar"), ("^f05", "receber")],
    "Pagamento-de-Profissionais": [("^10", "pagar")],
    "Painel-de-Chegada": [],
    "Previsao-de-Faturamento": [("^01", "relatorios")],
    "Prontuario-Configuracao": [("^12", "inicio")],
    "Recebimento-na-Agenda": [("^03", "acessos"), ("^1[023]", "receber")],
    "Revisao-Cadastral": [("^(0[123489]|10)", "pacientes")],
    "Totem-de-Checkin": [],
    "WhatsApp": [("^1[01]-", "pacientes")],
    "Consultorio/3-Receber-o-Pagamento": [("^1[235]", "medico")],  # menus de capturar_menu_consultorio.js
}
# segunda leva (CLI-000147): os prints originais estão em BASE2
BASE2 = "956c509"
ESTADOS2 = {
    "Cadastro-Centro-de-Custo": [], "Cadastro-Plano-de-Contas": [], "Layout-de-Contrato": [], "Prontuario-Auditoria": [],
    "Conciliacao-Bancaria-OFX": [("^0[16]", "movimentos"), (".", "ofx")],
    "Contas-Recorrentes": [("^05", "pagar")],
    "Contas-a-Pagar": [(".", "pagar")],
    "Contas-a-Receber": [("^R03", "nenhum"), (".", "receber")],
    "Contrato": [("^16", "receber"), ("^2[45]", "nenhum"), (".", "contrato")],
    "Dashboard-Financeiro-e-Fluxo-Caixa": [("^(0|A01)", "dashfin"), (".", "fluxo")],
    "Dashboard-de-Agenda": [("^(2[234]|42)", "nenhum"), (".", "dashagenda")],
    "Estorno-de-Baixas": [("^(01|15)", "dashfin"), ("^(02|03|16|17|18)", "nenhum"), ("^(04|19)", "movimentos"), ("^0", "receber"), (".", "pagar")],
    "Modulo-de-Caixa": [("^08b", "receber"), ("^(18|20)", "caixasolicitacoes"), ("^2[23]", "caixas"), (".", "meucaixa")],
    "Movimentos-Financeiros": [(".", "movimentos")],
    "Responsaveis-do-Paciente": [("pessoa", "pessoa"), (".", "pacientes")],
    "Area-do-Profissional": [("^p01", "inicio"), ("^p0[23]", "agenda"), ("^p04", "pacientes"), ("^p0[56]", "prontuario"),
                             ("^p08", "atendimento"), ("^p09", "protocolo"), ("^p10", "perfil")],
    "Prontuario-Uso": [(".", "prontuario")],
}
ESTADOS.update(ESTADOS2)
PROFISSIONAL = {"Area-do-Profissional", "Prontuario-Uso"}
# prints da clínica sem Receituário, Contrato, Termos, Caixa e Protocolo
REDUZIDO = {"Painel-de-Chegada": ".", "Revisao-Cadastral": ".", "Totem-de-Checkin": ".", "Checkin": "^1[01]", "Prontuario-Configuracao": "^M0[134567]",
            "Contas-a-Receber": "^[CR]0", "Dashboard-Financeiro-e-Fluxo-Caixa": "^A0", "Dashboard-de-Agenda": "^E0", "Responsaveis-do-Paciente": ".", "Prontuario-Uso": "^U0"}


def linha_divisoria(g, topo, larg, dif=1.5):
    """Linha fina abaixo da logo: mais clara que as vizinhas e uniforme na largura do menu."""
    for y in range(topo + 45, topo + 85):
        faixa = g[y, 12:larg - 12]
        if faixa.std() < 3 and faixa.mean() > g[y - 2, 12:larg - 12].mean() + dif and faixa.mean() > g[y + 2, 12:larg - 12].mean() + dif:
            return y - topo
    return None


def trocar(args):
    rotina, rel, pasta_menus = args
    nome = os.path.basename(rel)
    dados = subprocess.run(["git", "show", f"{BASE2 if rotina in ESTADOS2 else BASE}:" + (rel.replace("/screenshots/", "/") if rotina == "Prontuario-Auditoria" else rel)], cwd=RAIZ, capture_output=True).stdout
    img = Image.open(io.BytesIO(dados)).convert("RGB")
    a = np.asarray(img).astype(np.float32).copy()
    H, W = a.shape[:2]
    col = a[:, 3]
    prof = rotina in PROFISSIONAL
    cor = np.array(AZUL if prof else [FUNDO] * 3, np.float32)
    claro_fundo = cor.max()
    if prof:
        escuro = (col.max(axis=1) <= claro_fundo + 9) & (np.abs(col - cor * (col.max(axis=1) / claro_fundo)[:, None]).max(axis=1) <= 5)
    else:
        escuro = (col.max(axis=1) <= FUNDO + 9) & (col.max(axis=1) - col.min(axis=1) <= 14)  # o painel da TV é azul-escuro e não tem menu
    if rotina == "Prontuario-Configuracao" and a[H // 2, 3, 2] > a[H // 2, 3, 0] * 1.4:  # menu azul antigo do profissional: só Atendimento e Protocolo perderam a seta
        a[190:270, 160:190] = a[190:270, 150:151]
        Image.fromarray(a.astype(np.uint8)).save(os.path.join(RAIZ, rel))
        return rel, "setas do profissional"
    if rotina.startswith("Consultorio"):  # nenhuma janela chega ao menu nesses prints: basta igualar o fundo
        medico = any(re.search(rx, nome) for rx, _ in ESTADOS[rotina])
        menu = np.asarray(Image.open(os.path.join(pasta_menus, "pacientesdia-medico-230.png" if medico else "nenhum-consultorio-230.png")).convert("RGB")).astype(np.float32)
        a[70:H, :230] = menu[70:H] * (a[H - 60, 3] / menu[H - 60, 3])
        Image.fromarray(a.clip(0, 255).round().astype(np.uint8)).save(os.path.join(RAIZ, rel), optimize=True)
        return rel, "medico" if medico else "consultorio"
    if W != 1600 or escuro.mean() < .3:
        return rel, "sem menu"
    ys = np.where(escuro)[0]
    topo, fim = int(ys[0]), int(ys[-1]) + 1
    if topo < 30:
        topo = 0
    g = a.max(axis=2)
    gl = a[..., 0] if prof else g  # no menu azul a linha da logo é cinza: só o vermelho muda
    # print mais alto que a janela do navegador: o escurecimento para no meio e o resto fica normal
    normal = col.max(axis=1) >= claro_fundo - 2
    quebra = fim
    while quebra > topo and normal[quebra - 1]:
        quebra -= 1
    if quebra <= topo + 100:
        quebra = fim
    fundo = np.array([np.percentile(col[topo:quebra, c], 90) for c in range(3)])
    k = min(1.0, fundo.max() / claro_fundo)
    kl = np.full(H, k, np.float32)  # escurecimento por linha
    kl[quebra:fim] = 1.0
    livre = np.abs(g[topo:fim, 196] - claro_fundo * kl[topo:fim]) < 5  # linhas sem janela por cima do menu
    menu230 = np.abs(g[topo:fim, 226] - claro_fundo * kl[topo:fim]) < 5
    larg = 230 if (livre & menu230).sum() > .5 * max(1, livre.sum()) else 200
    if rotina == "Contas-a-Pagar" and nome[:2] in ("03", "04"):  # a sombra da janela encosta na borda do menu e engana a medida
        larg = 230
    div = 70 if "a01b" in nome else linha_divisoria(gl, topo, larg) or linha_divisoria(gl, topo, larg, 1.5 * k)

    estado = next((e for rx, e in ESTADOS[rotina] if re.search(rx, nome)), "nenhum")
    modulos = "reduzido" if re.search(REDUZIDO.get(rotina, "$^"), nome) else "completo"
    menu = np.asarray(Image.open(os.path.join(pasta_menus, f"{'prof-' if prof else ''}{estado}-{modulos}-{larg}.png")).convert("RGB")).astype(np.float32)
    div_novo = linha_divisoria(menu[..., 0] if prof else menu.max(axis=2), 0, larg)
    corte = topo + (div if div else 57)
    n = fim - corte
    if div_novo + n > len(menu):  # print mais alto que a captura do menu: completa com o fundo
        menu = np.vstack([menu, np.repeat(menu[-1:], div_novo + n - len(menu), axis=0)])
    novo = menu[div_novo:div_novo + n].copy()

    if "a01b" in nome:  # fundo desfocado atrás do aviso
        novo = np.asarray(Image.fromarray(novo.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
    velho = a[corte:fim, :larg]
    if np.abs(fundo - cor * k).max() > 3:  # véu colorido do tour
        claro = np.percentile(velho.reshape(-1, 3), 99.9, axis=0)
        ganho = (claro - fundo) / (255 - cor)
        novo = novo * ganho + (fundo - cor * ganho)
    elif k < .97:
        novo *= kl[corte:fim, None, None]
        # janela aberta por cima do menu: tudo que é mais claro do que o menu escurecido poderia ser
        janela = g[topo:quebra, :larg] > 255 * k + 12
        lin, cols = np.where(janela.sum(axis=1) > 15)[0], np.where(janela.sum(axis=0) > 25)[0]
        if len(lin) and len(cols):
            y0, y1, x0 = lin[0] + topo, lin[-1] + topo + 1, cols[0]
            if y1 >= quebra - 3 and quebra < fim:  # janela mais alta que a tela continua até o fim do escurecimento
                y1 = quebra
            sombra = Image.new("L", (larg + 60, H + 60), 0)  # sombra padrão do Bootstrap: 0 .5rem 1rem rgba(0,0,0,.5)
            sombra.paste(128, (x0, y0 + 8, larg + 60, y1 + 8))
            sombra = np.asarray(sombra.filter(ImageFilter.GaussianBlur(8))).astype(np.float32)[corte:fim, :larg] / 255
            sombra = np.where(np.arange(corte, fim)[:, None] < quebra, sombra, 0)
            novo *= (1 - sombra)[..., None]
            if y1 > corte:
                i0 = max(0, y0 - corte)
                novo[i0:y1 - corte, x0:] = velho[i0:y1 - corte, x0:]
    a[corte:fim, :larg] = novo
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(os.path.join(RAIZ, rel), optimize=True)
    return rel, f"{estado} {modulos} {larg} div={div} k={k:.2f} quebra={quebra}/{fim}"


if __name__ == "__main__":
    menus = sys.argv[1]
    rotinas = sys.argv[2].split(",") if len(sys.argv) > 2 else [x for x in ESTADOS if x not in ESTADOS2]
    tarefas = []
    for r in rotinas:
        saida = subprocess.run(["git", "ls-tree", "-r", "--name-only", BASE2 if r in ESTADOS2 else BASE, r + "/scripts"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8").stdout
        if r == "Prontuario-Auditoria":  # os prints ficavam soltos em scripts/
            saida = saida.replace("/scripts/", "/scripts/screenshots/")
        tarefas += [(r, p, menus) for p in saida.splitlines() if p.endswith(".png") and "/screenshots/" in p and "ZZ" not in p]
    with ProcessPoolExecutor(6) as ex:
        for rel, res in ex.map(trocar, tarefas):
            print(rel.replace("/scripts/screenshots", ""), "|", res)
