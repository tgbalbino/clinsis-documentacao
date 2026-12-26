# -*- coding: utf-8 -*-
# Gera o PDF/MD do retorno de consulta a partir de scripts/screenshots (ver capture.js e dash.js).
import os
import shutil
import sys

from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
ROTINA = os.path.dirname(BASE)
sys.path.insert(0, os.path.join(os.path.dirname(ROTINA), "_scripts-comuns"))
from doc_common import render_pdf, render_md

SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

# o quadro do dashboard é estreito: centraliza num fundo branco para não ser ampliado demais
quadro = Image.open(os.path.join(SHOTS, "12-dashboard.png")).convert("RGB")
if quadro.width < 1000:
    fundo = Image.new("RGB", (1000, quadro.height + 20), "white")
    fundo.paste(quadro, ((1000 - quadro.width) // 2, 10))
    fundo.save(os.path.join(SHOTS, "12-dashboard.png"))

VERSAO, DATA = "1.0", "26/12/2026"
TITULO = "Retorno de consulta"
SUBTITULO = "Simulação de marcação de um retorno, do prazo ao relatório"
INTRO = ("O retorno é a volta do paciente por causa de uma consulta anterior. Ele <b>não gera cobrança nem entra "
         "no faturamento</b>. Este guia simula dois retornos: um dentro do prazo e outro fora dele. "
         "Nomes e datas são fictícios.")

blocks = [
    ('h1', 'Antes de começar'),
    ('p', 'O retorno precisa estar habilitado para a clínica (opção <b>AG_RETORNO</b>, feita pelo suporte) e vale '
          'para a agenda por data. No exemplo, a Dra. Ana Modelo atendeu dois pacientes em 04/01/2027.'),
    ('h2', '1. Definir o prazo de retorno'),
    ('p', 'Em <b>Configurações &gt; Prazo de Retorno</b> (somente administrador), informe o prazo padrão da clínica. '
          'Depois cadastre as exceções. No exemplo, a clínica usa <b>30 dias</b> e a Dra. Ana usa <b>15 dias</b>, '
          'com 1 retorno por consulta.'),
    ('img', '01-prazo.png', 'Prazo padrão de 30 dias e exceção de 15 dias para a Dra. Ana'),
    ('p', 'Vale a regra mais específica: profissional com especialidade, depois profissional, depois especialidade, '
          'e por fim o padrão da clínica. O número 0 significa sem limite.'),

    ('pagebreak',),
    ('h1', 'Retorno dentro do prazo'),
    ('h2', '2. Localizar a consulta na agenda'),
    ('img', '02-agenda.png', 'Consultas de 04/01 com presença lançada'),
    ('h2', '3. Abrir o menu da consulta e escolher "Agendar retorno"'),
    ('img', '03-menu.png', 'Menu da linha da consulta'),
    ('h2', '4. Escolher o novo horário'),
    ('p', 'A faixa amarela mostra o paciente, a consulta de origem e a data limite (19/01, 15 dias). A agenda passa a '
          'exibir somente os horários livres que servem para o retorno. Clique no botão <b>+</b> do horário desejado.'),
    ('img', '04-faixa.png', 'Modo "Agendando retorno"'),
    ('h2', '5. Conferir o formulário e salvar'),
    ('p', 'Paciente, especialidade, tipo <b>Retorno</b> e origem já vêm preenchidos. Para uma consulta feita antes de '
          'a clínica usar o sistema, use <b>Informar manualmente</b>.'),
    ('img', '05-formulario.png', 'Formulário preenchido com a origem vinculada'),
    ('p', 'Como a consulta de origem está na mesma agenda, o sistema avisa que o paciente já tem um horário. '
          'É o esperado em um retorno: escolha <b>Incluir mesmo assim</b>.'),
    ('img', '06-ja-existe.png', 'Aviso de agendamento já existente'),
    ('img', '07-gravado.png', 'Retorno da paciente Carla gravado em 11/01'),

    ('h1', 'Retorno fora do prazo'),
    ('h2', '6. O sistema avisa já no formulário'),
    ('p', 'O paciente Diego consultou em 04/01 e o retorno foi pedido para 25/01: são 21 dias, acima dos 15.'),
    ('img', '08-fora-do-prazo.png', 'Aviso de prazo no formulário'),
    ('h2', '7. Confirmar ou cancelar'),
    ('p', 'Ao salvar (depois do aviso de horário já existente), o sistema pergunta se deseja marcar mesmo assim. '
          'O retorno não é bloqueado, e o usuário que confirmou fica registrado.'),
    ('img', '09-confirmar.png', 'Janela "Confirmar retorno"'),
    ('img', '10-agenda-final.png', 'Os dois retornos na agenda'),
    ('aviso', 'Queixa nova ou quadro diferente é uma nova consulta, não um retorno.'),

    ('pagebreak',),
    ('h1', 'Acompanhar os retornos'),
    ('h2', '8. Relatório de retornos'),
    ('p', 'Em <b>Relatórios &gt; Retornos</b>, na visão <b>Detalhado</b>, cada retorno mostra a origem, os dias '
          'passados, o prazo, a situação e quem confirmou. A chave <b>Somente fora do prazo</b> filtra as exceções. '
          'O botão <b>Exportar</b> gera a planilha.'),
    ('img', '11-relatorio.png', 'Relatório detalhado de janeiro/2027'),
    ('h2', '9. Dashboard da agenda'),
    ('p', 'No mês pesquisado, o quadro <b>Particular x Convênio</b> traz o total de retornos, presenças e faltas e '
          'quantos ficaram fora do prazo. Só entram retornos com presença ou falta já lançada. '
          'Clique em <b>Retornos</b> para abrir o relatório.'),
    ('img', '12-dashboard.png', 'Resumo dos retornos no dashboard (presenças simuladas)'),
]

NOME = 'Documentacao_Retorno_de_Consulta'
render_pdf(blocks, os.path.join(ENTREGA, NOME + '.pdf'), TITULO, SUBTITULO, VERSAO, DATA, SHOTS,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, NOME + '.md'), TITULO, SUBTITULO, VERSAO, DATA, intro_texto=INTRO)
for ext in ('.pdf', '.md'):
    shutil.copy(os.path.join(ENTREGA, NOME + ext), os.path.join(ROTINA, NOME + ext))
print('ok')
