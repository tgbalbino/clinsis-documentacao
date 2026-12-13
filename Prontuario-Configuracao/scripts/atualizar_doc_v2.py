# -*- coding: utf-8 -*-
"""Aplica no doc.py e no narracoes.json as mudanças do manual Prontuário - Configuração v2.0 (dez/2026). Rode uma vez."""
import json
import re

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo, 1)


pass
pass

# --- Tipos: novo e editar
a = s.index("    ('p', '<b>Novo:</b> informe apenas o nome do tipo")
b = s.index("    ('p', '<b>Modelo</b> (botão azul ou verde)")
s = s[:a] + """    ('p', '<b>Novo:</b> informe o nome do tipo e, se quiser, a <b>Descrição/Instruções</b> (até 5.000 caracteres) e clique em Salvar. O tipo nasce sem nenhuma alínea, então ainda não '
          'serve para preencher: o próximo passo é cadastrar as alíneas.'),
    ('img', '02-tipo-novo.png', 'Novo tipo: nome e Descrição/Instruções (opcional).'),
    ('p', '<b>Editar</b> (botão amarelo): permite ajustar dois campos.'),
    ('tabelagen', ['Campo', 'Para que serve'], [
        ['Visível na agenda para preenchimento dos profissionais?', 'Quando marcado, o tipo aparece na lista de tipos da tela <b>Agenda resumida</b>, permitindo criar o prontuário direto a partir da agenda. Na lista de Tipos aparece como "Sim" ou "Não".'],
        ['Descrição/Instruções (opcional)', 'Orientações que o profissional deve consultar durante o preenchimento. O texto aparece num quadro <b>Descrição/Instruções</b> no alto do prontuário, em todas as alíneas (no celular, recolhido, com um botão para abrir). Use para lembrar regras, como o que não pode faltar no relatório.'],
    ], [6, 11.5]),
    ('img', '04-tipo-alterar.png', 'Editar tipo: "Visível na agenda" e Descrição/Instruções. Ao salvar, a tela mostra "Salvo!".'),
    ('aviso', 'O antigo campo <b>Dias</b> não existe mais na tela: ele era gravado no tipo, mas nenhuma tela usava esse número.'),
""" + s[b:]

# --- Alíneas: copiar
trocar("""    ('h2', '2.1 Alínea de Marcação (lista de opções)'),""", """    ('p', '<b>Ações de cada alínea.</b> Na linha de cada alínea ficam três botões: <b>Copiar</b> (cinza), <b>Editar</b> (azul) e <b>Excluir</b> (vermelho). '
          'Copiar abre a janela <b>Alínea - Copiar</b>, já preenchida com o tipo de campo e, na Marcação, com as opções; escolha o <b>tipo de prontuário</b> de destino (pode ser o mesmo ou outro), digite o <b>título</b> da nova alínea e clique em Salvar. '
          'Nada é gravado antes do Salvar. Serve para reaproveitar um campo, como "Queixa principal", em vários tipos.'),
    ('img', '07c-alinea-copiar.png', 'Copiar alínea: escolha o tipo de destino e dê um título novo.'),

    ('h2', '2.1 Alínea de Marcação (lista de opções)'),""")

open(p, 'w', encoding='utf8').write(s)

n = json.load(open('narracoes.json', encoding='utf8'))
por = {i['audio']: i for i in n}
por['02.wav']['texto'] = ("Para criar um tipo, clique em Novo e informe o nome. Se quiser, preencha a Descrição e Instruções: um texto com "
                          "orientações que o profissional vê no alto do prontuário durante o preenchimento. O tipo nasce vazio, sem nenhum "
                          "campo. Por isso, o próximo passo é sempre cadastrar as alíneas dele.")
por['03.wav']['texto'] = ("No botão amarelo, você edita o tipo. A opção Visível na agenda faz o tipo aparecer na Agenda resumida, para criar o "
                          "prontuário direto a partir da agenda, e a Descrição e Instruções pode ser ajustada. O botão Modelo permite anexar "
                          "um arquivo, como um formulário em Word, para os profissionais baixarem. E só é possível excluir um tipo que "
                          "nunca teve prontuários.")
por['05.wav']['texto'] = ("Ao filtrar por um tipo, você vê as alíneas dele na ordem em que aparecerão para o profissional. Em cada linha, os "
                          "botões Copiar, Editar e Excluir. Copiar leva a alínea para o mesmo tipo ou para outro, com um título novo, e só "
                          "grava ao salvar. Atenção: o sistema não impede dois nomes iguais, então confira para não duplicar.")
por['08.wav']['texto'] = "A lista mostra os textos do profissional, com opção de visualizar, alterar ou excluir."
copiar = {"audio": "13.wav", "imagem": "07c-alinea-copiar.png",
          "texto": ("Na janela Copiar alínea, escolha o tipo de prontuário de destino, o mesmo ou outro, e digite o título da nova alínea. "
                    "Nada é gravado antes de salvar.")}
lista = list(n)
# insere o trecho de cópia logo depois do trecho que fala das alíneas do tipo (05.wav)
pos = [i['audio'] for i in lista].index('05.wav') + 1
lista = lista[:pos] + [copiar] + lista[pos:]
saida = [{"audio": f"{i:02d}.wav", "imagem": it['imagem'], "texto": it['texto']} for i, it in enumerate(lista, 1)]
json.dump(saida, open('narracoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(saida), 'trechos')
