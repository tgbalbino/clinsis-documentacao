# -*- coding: utf-8 -*-
"""Troca os dados pessoais dos prints desta rotina por dados fictícios ou asteriscos.
O YouTube removeu o vídeo em 27/12/2026 por mostrar CPF, nascimento, endereço e celular.
Rodar depois de capture.js e antes de montar o vídeo e o PDF: python anonimizar_prints.py"""
import os
from collections import Counter
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screenshots')
FONTE = os.environ.get('FONTE_PRINTS', 'C:/Windows/Fonts/SourceSansPro-Regular.ttf')
NOME = 'Paciente Demonstração'
CPF, NASC, CEL, CEP, TXT = '***.***.***-**', '**/**/****', '(**) * ****-****', '*****-***', '**********'


def trocar(im, x, yc, larg, texto, tam=16, alt=20):
    """Cobre a faixa com a cor de fundo dela (a mais comum) e escreve o texto novo na cor do antigo (a mais distante do fundo)."""
    cx = (x - 1, yc - alt // 2, x + larg, yc + alt // 2 + 1)
    cores = Counter(im.crop(cx).get_flattened_data())
    fundo = cores.most_common(1)[0][0]
    tinta = max(cores, key=lambda c: sum(abs(a - b) for a, b in zip(c, fundo)))
    d = ImageDraw.Draw(im)
    d.rectangle(cx, fill=fundo)
    if texto:
        d.text((x, yc + tam * 0.33), texto, font=ImageFont.truetype(FONTE, tam), fill=tinta, anchor='ls')


def ficha(im, dy=0, nome=NOME, cel2=False, topo=True):
    """Formulário do paciente. dy = deslocamento da rolagem."""
    t = lambda x, y, w, s, tam=16: trocar(im, x, y + dy, w, s, tam)
    if topo:
        t(263, 141, 300, nome, 15); t(595, 141, 150, CPF, 15); t(928, 141, 150, NASC, 15)
        t(611, 291, 390, nome); t(1041, 291, 120, NASC)
    t(288, 291, 100 if not topo else 125, CPF)
    t(288, 352, 100 if not topo else 280, 'Mãe Demonstração' if topo else 'Mãe')
    if topo:
        t(611, 352, 175, 'Pai Demonstração')
    t(288, 510, 175, CEP); t(503, 510, 390, TXT); t(934, 510, 65, '***'); t(1256, 510, 280, TXT)
    t(507, 571, 265, TXT)
    t(288, 662, 280, '*****'); t(611, 662, 280, NASC); t(934, 662, 280, '*****'); t(1256, 662, 280, '*****')
    t(288, 728, 175, CEL); t(1149, 728, 390, TXT)
    if cel2:
        t(503, 728, 175, CEL)


def abrir(n): return Image.open(os.path.join(SHOTS, n)).convert('RGB')
def salvar(im, n): im.save(os.path.join(SHOTS, n)); print('ok', n)


im = abrir('02-paciente-sem-responsavel.png'); ficha(im, cel2=True); salvar(im, '02-paciente-sem-responsavel.png')

im = abrir('03-paciente-com-responsavel.png'); ficha(im)
trocar(im, 921, 922, 130, CPF, 15); salvar(im, '03-paciente-com-responsavel.png')

im = abrir('04-modal-novo.png')
modal = im.crop((401, 29, 1199, 477))
# nome atrás da janela: repõe a sombra coluna a coluna (a linha 130 não tem texto) e a janela volta por cima
for x in range(262, 401):
    im.paste(im.getpixel((x, 130)), (x, 131, x + 1, 152))
ImageDraw.Draw(im).text((263, 146), NOME, font=ImageFont.truetype(FONTE, 15), fill=(15, 17, 19), anchor='ls')
im.paste(modal, (401, 29))
ficha(im, topo=False)
trocar(im, 921, 922, 130, CPF, 15)
for x, y, w, s in [(428, 148, 150, CPF), (428, 209, 150, CEL), (428, 307, 150, CEP), (623, 307, 350, TXT),
                   (1014, 307, 150, '***'), (623, 369, 150, TXT), (953, 369, 200, TXT)]:
    trocar(im, x, y, w, s)
trocar(im, 623, 208, 110, NASC, alt=24)  # mais alto: cobre o realce azul do dia
salvar(im, '04-modal-novo.png')

for n in ('05-tabela-com-responsavel.png', '06-salvo.png'):
    im = abrir(n); ficha(im, -29)
    trocar(im, 951, 893, 130, CPF, 15); trocar(im, 951, 923, 130, CPF, 15); salvar(im, n)

# Lista atrás da janela de filtros: desfocada (só a janela interessa)
im = abrir('01-pessoa-filtro.png')
janela = im.crop((401, 29, 1199, 397))
im.paste((122, 122, 124), (401, 29, 1199, 397))  # sem isso o branco da janela vaza no desfoque
im.paste(im.crop((244, 178, 1130, 1000)).filter(ImageFilter.GaussianBlur(7)), (244, 178))
im.paste(janela, (401, 29)); salvar(im, '01-pessoa-filtro.png')

im = abrir('07-pessoa-responsavel.png')
for y in (196, 230, 263):
    trocar(im, 489, y, 95, CPF, 15)
for y in (196, 263):
    trocar(im, 835, y, 130, TXT, 15)
    trocar(im, 659, y, 115, CEL, 15)
salvar(im, '07-pessoa-responsavel.png')
