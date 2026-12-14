# -*- coding: utf-8 -*-
"""Aplica no doc.py e no narracoes.json as mudanças da Área do Profissional v2.0 (dez/2026). Rode uma vez: python atualizar_doc_v14.py"""
import json
import re

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo, 1)


s = re.sub(r"VERSAO = '[^']*'", "VERSAO = '2.0'", s, count=1)
s = re.sub(r"DATA = '[^']*'", "DATA = '12/12/2026'", s, count=1)

trocar("""    ('h2', 'Cartões de atalho'),""", """    ('h2', 'Acesso rápido: evolução por áudio'),
    ('p', 'No alto da Home, o cartão <b>Acesso rápido — Evolução por áudio</b> permite ditar uma evolução em vez de digitar. Toque no <b>microfone</b> e confirme a gravação antes de falar. '
          'A janela tem três etapas: <b>1. Gravar</b>, <b>2. Conferir dados</b> e <b>3. Salvar rascunho</b>. A evolução é salva como <b>rascunho</b>: você a revisa e finaliza depois, no prontuário. '
          'O link <b>Áudios salvos</b> mostra as gravações já feitas.'),
    ('img', 'p01c-audios-salvos.png', 'Evolução por áudio: etapas Gravar, Conferir dados e Salvar rascunho, com o exemplo de como ditar.'),
    ('tabelagen', ['Dica', 'Como funciona'], [
        ['Como ditar', 'Diga o paciente, a data e a evolução, por exemplo: "Paciente Maria Silva. Data 23 de outubro de 2026. Evolução: paciente relata melhora...".'],
        ['Nome do paciente', 'Pode falar nome e sobrenome, sem os nomes do meio.'],
        ['Limite', 'Uma evolução por gravação, de até 2 minutos.'],
        ['Data', 'Se não disser a data, o sistema sugere hoje, para você conferir antes de salvar.'],
        ['Chave de IA', 'A transcrição usa a sua chave pessoal do provedor, cadastrada em Perfil (veja o capítulo 7), e só funciona quando a clínica libera o recurso.'],
    ], [4, 13.5]),
    ('aviso', 'Revise sempre o texto transcrito antes de finalizar: o rascunho é uma sugestão a partir da fala e pode conter erros de nomes ou de termos técnicos.'),
    ('p', 'Ao abrir a Home no dia do aniversário de algum paciente da sua agenda, aparece o aviso <b>Pacientes aniversariantes</b> ("Hoje é dia de celebrar!"), com o nome e a data de nascimento. '
          'Na agenda resumida, um pequeno bolo marca o paciente aniversariante.'),

    ('h2', 'Cartões de atalho'),""")

trocar("""        ['Confirmação WhatsApp', 'Só aparece se o módulo WhatsApp estiver ativo.'],""",
       """        ['Confirmação WhatsApp', 'Coluna que mostra a resposta de cada paciente ao lembrete (confirmou, não vai ou sem resposta). Só aparece se o módulo WhatsApp Meta estiver ativo; o resumo de hoje e de amanhã também aparece nas telas de agenda do profissional.'],""")

trocar("""    ('h1', '8. Resumo: o que o profissional não faz'),""", """    ('p', '<b>Autenticação em duas etapas.</b> Em Perfil, o cartão <b>Autenticação em duas etapas</b> protege o acesso com um <b>aplicativo autenticador</b> no celular: depois da senha, o sistema pede o código de seis dígitos do aplicativo. '
          'É possível marcar o aparelho como de confiança para não pedir o código a cada entrada.'),
    ('p', '<b>IA para evolução diária.</b> Ainda em Perfil, o quadro <b>IA para evolução diária</b> guarda a sua <b>chave pessoal</b> do provedor de transcrição (Groq Whisper ou OpenAI Whisper). '
          'Ela só é usada para transcrever e revisar a evolução ditada, quando a clínica libera o recurso. Por segurança, a chave <b>nunca é exibida de novo</b>: depois de salvar, o campo fica vazio e o selo mostra <b>Configurada</b>; '
          'deixe vazio para manter a chave atual, ou cole outra para substituí-la.'),
    ('img', 'p10-perfil.png', 'Perfil: dados da conta, autenticação em duas etapas, chave de IA para a evolução diária e últimos acessos.'),

    ('h1', '8. Resumo: o que o profissional não faz'),""")

open(p, 'w', encoding='utf8').write(s)

n = json.load(open('narracoes.json', encoding='utf8'))
n[0]['texto'] = ("Esta é a Área do Profissional no ClinSis. O menu do profissional é menor que o do administrador, e algumas opções só "
                 "aparecem se a clínica ativou o módulo correspondente. Na Home ficam os atalhos para agenda, prontuário, protocolo e atendimentos.")
audio = {"audio": "00.wav", "imagem": "p01c-audios-salvos.png",
         "texto": ("No alto da Home, o acesso rápido Evolução por áudio permite ditar a evolução em vez de digitar. Toque no microfone e "
                   "confirme a gravação antes de falar. Diga o paciente, a data e a evolução, com nome e sobrenome, em até dois minutos. "
                   "Se não disser a data, o sistema sugere hoje. A evolução é salva como rascunho: você confere os dados, revisa o texto "
                   "e finaliza depois, no prontuário. A transcrição usa a sua chave pessoal, cadastrada em Perfil, e só funciona quando "
                   "a clínica libera o recurso.")}
n[3]['texto'] = ("A agenda resumida mostra seus pacientes agendados no mês, com a coluna Confirmação WhatsApp, que traz a resposta de cada "
                 "paciente ao lembrete. Você pode alternar entre a visão por paciente e a visão em tabela, filtrar por dia, hora e paciente, "
                 "e criar um prontuário com dois cliques no paciente. Um bolo marca o paciente que faz aniversário.")
n[-1]['texto'] = ("Por fim, em Perfil você vê os dados da sua conta, pode alterar nome, e-mail e data de nascimento, e trocar a sua senha. "
                  "A autenticação em duas etapas protege o acesso com um aplicativo autenticador. O quadro de IA para evolução diária guarda a "
                  "sua chave pessoal, que nunca é exibida de novo. O quadro Últimos acessos mostra os cinco acessos mais recentes ao seu "
                  "usuário. Se algum não foi seu, altere a senha e avise o administrador.")
n = [n[0], audio] + n[1:]
saida = [{"audio": f"{i:02d}.wav", "imagem": it['imagem'], "texto": it['texto']} for i, it in enumerate(n, 1)]
json.dump(saida, open('narracoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(saida), 'trechos')
