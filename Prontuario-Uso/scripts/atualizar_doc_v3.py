# -*- coding: utf-8 -*-
"""Aplica no doc.py e no narracoes.json as mudanças do manual Prontuário - Uso v2.0 (dez/2026)."""
import json

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo)


s = s.replace("VERSAO = '1.1'", "VERSAO = '2.0'").replace("DATA = '16/10/2026'", "DATA = '12/12/2026'")
trocar("'01-inbox.png'", "'N01-filtro.png'")
trocar("'13-lista-filtrada.png'", "'N02-lista.png'")
trocar("'06-pacientes-agenda.png'", "'N04-pacientes-agenda.png'")
trocar("'08-apos-adicionar.png'", "'N06-preencher.png'")
trocar("'15-visualizar.png'", "'N05-visualizar.png'")

trocar("""    ('img', '09-texto-padrao-confirmar.png'""", """    ('p', '<b>Estagiário assistente.</b> Quando a clínica tem estagiários cadastrados, aparece abaixo das tags o campo <b>Estagiário assistente</b>, que registra quem auxiliou no atendimento. '
          'Clique na <b>lupa</b> para pesquisar e escolher um estagiário ativo da clínica, e no <b>X</b> para remover. Só dá para alterar enquanto o prontuário é rascunho (não finalizado nem cancelado).'),
    ('p', '<b>Ditado na própria alínea.</b> Em alíneas de texto, como a da evolução diária, aparece um <b>botão de microfone</b> abaixo da caixa de texto e um seletor do <b>provedor</b> de transcrição (Groq Whisper ou OpenAI Whisper), '
          'que usa a chave pessoal cadastrada em Perfil. A tela avisa que <b>a revisão usa o provedor configurado e não altera o texto automaticamente</b>: você confere o que foi transcrito e salva. '
          'O mesmo ditado existe na Home, no cartão <b>Evolução por áudio</b> (veja o manual da Área do Profissional).'),
    ('img', '09-texto-padrao-confirmar.png'""")

trocar("""    ('p', 'O <b>olho</b> abre a visualização (só leitura), que também traz o botão <b>Página de impressão / Download</b>.'),""",
       """    ('p', 'O <b>olho</b> abre a visualização (só leitura), que também traz o botão <b>Imprimir / Download</b>. O cabeçalho mostra o número, o paciente, o tipo, a situação (Finalizado), a mãe, '
          'o <b>profissional com o seu registro profissional</b> (por exemplo, o número do conselho), a data de emissão e a data e hora da finalização. O registro também sai junto ao nome do profissional na impressão.'),""")
open(p, 'w', encoding='utf8').write(s)

n = json.load(open('narracoes.json', encoding='utf8'))
for it in n:
    it['imagem'] = {'01-inbox.png': 'N01-filtro.png', '13-lista-filtrada.png': 'N02-lista.png', '06-pacientes-agenda.png': 'N04-pacientes-agenda.png',
                    '08-apos-adicionar.png': 'N06-preencher.png'}.get(it['imagem'], it['imagem'])
por = {i['audio']: i for i in n}
por['04.wav']['texto'] = ("O prontuário abre para preenchimento. Você vê os dados do paciente, a data de emissão, que vem com a data de hoje, as "
                          "tags, o estagiário assistente, quando a clínica tem estagiários, e a primeira alínea. Use Anterior e Próxima para "
                          "navegar entre as alíneas, e salve cada uma separadamente.")
dito = {"audio": "12.wav", "imagem": "N06-preencher.png",
        "texto": ("Novidades no preenchimento. O campo Estagiário assistente registra quem auxiliou: use a lupa para escolher um estagiário "
                  "ativo e o X para remover, enquanto o prontuário é rascunho. Nas alíneas de texto, como a evolução diária, o botão de "
                  "microfone permite ditar, com o provedor de transcrição configurado no seu perfil. A revisão não altera o texto "
                  "automaticamente: confira o que foi transcrito antes de salvar.")}
visu = {"audio": "13.wav", "imagem": "N05-visualizar.png",
        "texto": ("Na visualização de um prontuário finalizado, o cabeçalho mostra o número, o paciente, a situação, o profissional com o seu "
                  "registro profissional e as datas de emissão e de finalização. O botão Imprimir ou Download gera o documento.")}
lista = list(n)
pos = [i['audio'] for i in lista].index('06.wav') + 1
lista = lista[:pos] + [dito] + lista[pos:]
pos = [i['audio'] for i in lista].index('11.wav') + 1
lista = lista[:pos] + [visu] + lista[pos:]
saida = [{"audio": f"{i:02d}.wav", "imagem": it['imagem'], "texto": it['texto']} for i, it in enumerate(lista, 1)]
json.dump(saida, open('narracoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(saida), 'trechos')
