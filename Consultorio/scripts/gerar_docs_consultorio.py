# -*- coding: utf-8 -*-
"""Gera PDF (completo e simplificado) e MD de cada rotina do Consultório a partir de narracoes.json."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
COMUNS = os.path.join(os.path.dirname(os.path.dirname(AQUI)), '_scripts-comuns')
sys.path.insert(0, COMUNS)
from doc_common import render_pdf, render_md

LINKS = {'1-Preparar-a-Agenda': 'https://youtu.be/7m-1uadm_VM', '2-Agendar-e-Marcar-Presenca': 'https://youtu.be/bwHALupZftE', '3-Receber-o-Pagamento': 'https://youtu.be/Mm7l_k6n0GE'}
VERSOES = {'1-Preparar-a-Agenda': ('1.1', '26/12/2026'), '2-Agendar-e-Marcar-Presenca': ('1.1', '26/12/2026')}  # a 3 continua na 1.0
ROTINAS = [
    ('1-Preparar-a-Agenda', 'Preparar_a_Agenda', 'Preparar a Agenda',
     'Consultório: como abrir a agenda do mês e definir os horários dos profissionais'),
    ('2-Agendar-e-Marcar-Presenca', 'Agendar_e_Marcar_Presenca', 'Agendar e Marcar Presença',
     'Consultório: como agendar o paciente e marcar a presença'),
    ('3-Receber-o-Pagamento', 'Receber_o_Pagamento', 'Receber o Pagamento',
     'Consultório: como receber o pagamento da consulta pela recepção ou pelo médico'),
]
for pasta, nome, titulo, sub in ROTINAS:
    if len(sys.argv) > 1 and pasta not in sys.argv[1:]:
        continue
    base = os.path.join(AQUI, '..', pasta, 'scripts')
    shots = os.path.join(base, 'screenshots'); ent = os.path.join(base, 'entrega'); os.makedirs(ent, exist_ok=True)
    itens = json.load(open(os.path.join(base, 'narracoes.json'), encoding='utf-8'))
    blocks = []
    versao, data = VERSOES.get(pasta, ('1.0', '23/12/2026'))
    for i, it in enumerate(itens, 1):
        blocks.append(('p', f'<b>Passo {i}.</b> {it["texto"]}'))
        blocks.append(('img', it['imagem'], f'Passo {i}'))
    render_pdf(blocks, os.path.join(ent, f'Documentacao_Consultorio_{nome}.pdf'), titulo, sub, versao, data, shots, video_nome=LINKS[pasta], simples=False)
    render_pdf(blocks, os.path.join(ent, f'Documentacao_Consultorio_{nome}_Simplificado.pdf'), titulo, sub, versao, data, shots, video_nome=LINKS[pasta], simples=True)
    render_md(blocks, os.path.join(ent, f'Documentacao_Consultorio_{nome}.md'), titulo, sub, versao, data, video_nome=LINKS[pasta])
    print('ok', pasta)
