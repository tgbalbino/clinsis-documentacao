# -*- coding: utf-8 -*-
"""Aplica no doc.py as mudanças do manual Dashboard de Agenda v4.0 (dez/2026). Rode uma vez: python atualizar_doc_v4.py"""
import re

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo, 1)


s = re.sub(r'VERSAO = "[^"]*"', 'VERSAO = "4.0"', s, count=1)
s = re.sub(r'DATA = "[^"]*"', 'DATA = "10/12/2026"', s, count=1)

trocar("""'exemplo real passo a passo (Setembro/2026).')""",
       """'exemplo real passo a passo (Setembro/2026).')
NOTA_DADOS = None""")

# --- filtro por competência
a = s.index("    ('h2', 'Onde encontrar e o filtro de período'),")
b = s.index("    ('h2', 'Atenção: o que o Dashboard conta como \"sessão\"'),")
s = s[:a] + """    ('h2', 'Onde encontrar e os filtros: competência e método'),
    ('p', 'Acesso em <b>Agenda → Dashboard Agenda</b> (perfil administrador). O Dashboard trabalha por <b>competência mensal</b>: escolha o <b>Mês</b> e o <b>Ano</b> e, se quiser, o <b>Método</b> '
          '(todos os métodos ou um específico, como JEDI ou Padrão), e clique em <b>Buscar</b>. O mês inteiro é sempre considerado, o que evita números de um intervalo incompleto. '
          'O botão de borracha volta ao mês corrente. O filtro de Profissional existe no sistema, mas não aparece na tela: o Dashboard mostra todos os profissionais juntos.'),
    ('tabelagen', ['Botão ou opção', 'Para que serve'],
     [['Buscar', 'Calcula o Dashboard para a competência e o método escolhidos.'],
      ['Ver sessões', 'Abre a lista das sessões registradas da competência (com Inclusão e Antecedência), com o botão <b>Exportar</b>.'],
      ['Relatório', 'Abre o relatório de Agenda da competência, já com o método escolhido. Só fica disponível para um mês completo com uma única agenda.'],
      ['Borracha', 'Volta ao mês corrente e a todos os métodos.'],
      ['Exibir indicadores resumidos', 'Liga ou desliga os cartões do topo (entradas, saídas e taxas). A escolha fica guardada para o usuário.']],
     [4.5, 13]),
    ('img', 'N01-topo.png', 'Dashboard filtrado para a competência Setembro/2026: filtros, entradas e saídas de pacientes e cards de sessões e taxas.'),
    ('aviso', 'Os números dos prints desta versão vêm do banco de demonstração em dezembro/2026 (competência Setembro/2026, em que o fechamento do mês marcou muitas sessões em branco como Ausente). '
              'Os exemplos passo a passo mais abaixo foram conferidos em 30/09/2026 e podem trazer números diferentes dos prints novos; o raciocínio de conferência é o mesmo.'),

    ('h2', 'Entradas e saídas de pacientes'),
    ('p', 'No alto, dois cartões comparam o mês com o anterior: <b>Entradas de pacientes</b> (registros de entrada de pacientes, pela <b>data da entrada</b> no mês) e '
          '<b>Saídas de pacientes</b> (registros de saída, pela <b>data da saída</b>), com a variação em relação ao <b>mês anterior</b>. Clique no cartão para ver a <b>evolução dos últimos 6 meses</b>, com gráfico e tabela '
          '(registros, pacientes e variação).'),
    ('img', 'N13-entradas-pacientes.png', 'Evolução das entradas de pacientes nos últimos 6 meses: gráfico e tabela com a variação mês a mês.'),

""" + s[b:]

# --- ocupação
trocar("""         ['Taxa de Ocupação', 'Total de Sessões ÷ Capacidade Total × 100 (o card mostra "7 de 99"). Capacidade = horários configurados para os profissionais no período, descontados os feriados.',""",
       """         ['Ocupação de Horários (antes "Taxa de Ocupação")', 'Horários com paciente ÷ horários disponíveis × 100 (o card mostra, por exemplo, "81 de 108"). Quando há mais de um paciente no mesmo horário e profissional (terapia de grupo), o horário conta uma vez. Capacidade = horários configurados para os profissionais, descontados os feriados. Clique no card para ver a <b>evolução da ocupação dos últimos 6 meses</b>.',""")

# --- novas seções antes do quadro resumo
trocar("""    ('h2', 'Quadro resumo: onde conferir cada informação'),""", """    ('h2', 'Evolução da ocupação de horários'),
    ('p', 'Ao clicar no card <b>Ocupação de Horários</b>, abre a janela <b>Evolução da ocupação de horários — últimos 6 meses</b>, com o gráfico da ocupação e uma tabela por mês: <b>horários ocupados</b>, '
          '<b>disponíveis</b>, <b>ocupação</b> e a variação em pontos percentuais (e, entre parênteses, a variação relativa) em relação ao <b>mês anterior</b> e ao <b>primeiro mês</b> da série. '
          'Serve para ver se a agenda está enchendo ou esvaziando. Meses sem agenda aparecem com 0 horários.'),
    ('img', 'N05b-ocupacao-historico.png', 'Evolução da ocupação de horários: gráfico e tabela com a variação em pontos percentuais.'),

    ('h2', 'Apurar operadoras (faturamento por convênio)'),
    ('p', 'No quadro <b>Faturamento por Convênio</b> (por data de recebimento, não por data da sessão), o botão <b>Apurar operadoras</b> abre a apuração do faturamento por operadora da competência. '
          'O quadro mostra, por operadora, o <b>valor faturado</b> e o <b>valor recebido</b> das guias recebidas no período; sem recebimento de guia, aparece "Nenhum recebimento de guia no período".'),
    ('img', 'N10-faturamento.png', 'Tabelas do final da tela e o quadro Faturamento por Convênio, com o botão Apurar operadoras.'),

    ('h2', 'Quadro resumo: onde conferir cada informação'),""")

open(p, 'w', encoding='utf8').write(s)
print('doc.py atualizado')
