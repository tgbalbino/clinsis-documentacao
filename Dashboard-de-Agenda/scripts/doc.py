# -*- coding: utf-8 -*-
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, "_scripts-comuns"))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = "4.0"
DATA = "26/12/2026"
TITULO = "Dashboard de Agenda"
SUBTITULO = "O que significa cada informação e como conferir cada uma no sistema"
VIDEO_NOME = "https://youtu.be/YqlpWYxrUGE"
INTRO = ('O <b>Dashboard de Agenda</b> reúne, num só lugar, números sobre os atendimentos de um '
         'período: sessões, pacientes, presença/falta, ocupação da agenda e faturamento por convênio. '
         'Este manual explica <b>o que cada card, gráfico e tabela representa</b>, <b>como o número é '
         'calculado</b> e, principalmente, <b>como conferir cada valor dentro do sistema</b> — com um '
         'exemplo real passo a passo (Setembro/2026).')
NOTA_DADOS = None
RODAPE = ('Documento gerado por teste manual guiado (navegador automatizado) em ambiente local de '
          'homologação, clínica de testes "Homologação" (Clínica 1), usuário administrador de teste. '
          'Nenhum dado de produção foi acessado.')

blocks = [
    ('h2', 'Onde encontrar e os filtros: competência e método'),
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

    ('h2', 'Atenção: o que o Dashboard conta como "sessão"'),
    ('aviso', '<b>O Dashboard só enxerga sessões que já têm uma data registrada.</b> O sistema só grava '
              'essa data quando a sessão é marcada como <b>PRESENTE, AUSENTE, AUSENTE - JUSTIFICATIVA ou '
              'REMARCAÇÃO</b>. Por isso: (1) sessões ainda em branco (sem marcação) '
              '<b>não aparecem</b> nas taxas e nos cards do topo (elas são mostradas à parte, em "Sessões passadas sem marcação" e no quadro "Sessões passadas do mês"); (2) <b>PAC. DESMARCOU</b> e <b>PRO. DESMARCOU</b> <b>não aparecem</b> '
              '(por isso o gráfico não tem fatias de desmarcação). Em outras palavras, o '
              'Dashboard mostra <b>sessões registradas</b>, e não todas as sessões agendadas — a própria tela traz esse aviso e os cards foram renomeados para deixar isso claro.'),
    ('p', '<b>Exemplo real (Agenda de Setembro/2026):</b> a agenda tem 76 sessões previstas — 69 ainda '
          'pendentes, 3 marcadas como Presente e 4 como Ausente. O Dashboard mostra <b>7</b> '
          '(3 + 4). Os relatórios de Agenda (que contam as sessões previstas) mostram 76.'),

    ('h2', 'Exemplo passo a passo: conferindo Sessões Registradas, Presença e Absenteísmo'),
    ('p', 'Estes números do Dashboard de Setembro: <b>Sessões Registradas = 7</b>, <b>Taxa de Presença = '
          '42,9%</b>, <b>Taxa de Absenteísmo = 57,1%</b>. Para conferir dentro da Agenda:'),
    ('tabelagen', ['Passo', 'O que fazer'],
     [
         ['1', 'Menu <b>Agenda</b> → na linha do mês (2026 / SETEMBRO) clique em <b>Acessar</b>.'],
         ['2', 'Clique em <b>Filtros</b>. No campo <b>Sessão 1</b>, escolha <b>PRESENTE</b> e clique em <b>Filtrar</b>. Veja no rodapé: <b>"Total de registros: 2"</b>.'],
         ['3', 'Repita trocando para <b>Sessão 2</b> (resultado: 0), <b>Sessão 3</b> (0), <b>Sessão 4</b> (1) e <b>Sessão 5</b> (0). Some: 2 + 0 + 0 + 1 + 0 = <b>3 presentes</b>.'],
         ['4', 'Repita tudo com <b>AUSENTE</b>: Sessão 1 = 1, Sessão 2 = 2, Sessão 3 = 1, Sessão 4 = 0 e Sessão 5 = 0. Soma = <b>4 ausentes</b>.'],
         ['5', 'Sessões Registradas = 3 + 4 = <b>7</b>. Taxa de Presença = 3 ÷ 7 = <b>42,9%</b>. Taxa de Absenteísmo = 4 ÷ 7 = <b>57,1%</b>. Bate com o Dashboard.'],
     ], [1.6, 15.9]),
    ('img', '22-agendamento-grade-mes.png', 'Tela Agenda de Setembro/2026 (botão Acessar): sem filtros mostra 27 linhas de agendamento (cada linha pode ter até 5 sessões).'),
    ('img', '23a-modal-filtro-sessao1-presente.png', 'Filtros → Sessão 1 = PRESENTE.'),
    ('img', '23-agendamento-filtro-sessao1-presente.png', 'Resultado: "Total de registros: 2" — as linhas cuja Sessão 1 é PRESENTE.'),
    ('aviso', 'Por que somar as 5 colunas? A grade tem <b>uma linha por agendamento</b>, com até 5 sessões '
              '(Sessão 1 a 5). O Dashboard conta <b>cada sessão</b>, então é preciso somar o resultado de '
              'cada coluna. Se o período passar de um mês, repita para cada mês (a Agenda é mensal) e '
              'some — o Dashboard usa a <b>data da sessão</b>, não o mês da agenda.'),

    ('h2', 'Taxa de Absenteísmo: o que é e como conferir'),
    ('p', '<b>Absenteísmo</b> é o nome técnico das <b>faltas</b>: de cada 100 sessões em que o paciente deveria comparecer, '
          'quantas ele faltou. No ClinSis a conta é <b>Ausentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100</b>, a mesma base da Taxa de Presença '
          '(Presença + Absenteísmo + Justificadas somam 100%). Só entram na conta as sessões já <b>marcadas</b> como '
          '<b>PRESENTE</b>, <b>AUSENTE</b> ou <b>AUSENTE - JUSTIFICATIVA</b>; a justificada conta na base mas não no percentual de faltas. '
          'Remarcações, desmarcações e sessões em branco <b>ficam fora</b> da fórmula. '
          '<b>Atenção:</b> por isso as duas taxas valem só para as sessões marcadas (os cards trazem a dica "das marcadas"); '
          'veja a seção "Quanto já foi marcado" mais abaixo.'),
    ('p', '<b>Exemplo de Setembro/2026:</b> 3 presentes e 4 ausentes. Absenteísmo = 4 ÷ (3 + 4) × 100 = <b>57,1%</b> '
          '(e a Presença é 3 ÷ 7 = 42,9%). O card é vermelho e, ao clicar nele, abre a lista das sessões que faltaram.'),
    ('tabelagen', ['Onde conferir', 'Como'],
     [
         ['No próprio Dashboard', 'Clique no card <b>Taxa de Absenteísmo</b>: abre a lista <b>Ausentes (4)</b>, com data, sessão, paciente, profissional, especialidade, operadora, status, inclusão e antecedência. O total da lista é o numerador da taxa.'],
         ['Agenda (grade do mês)', 'Agenda → Acessar → Filtros → Sessão 1 a 5 = <b>AUSENTE</b> e depois <b>PRESENTE</b>, somando as cinco colunas (passo a passo acima).'],
         ['Relatório Agenda - Qtd Marcação', 'Relatórios → Agenda - Qtd Marcação (escolha a agenda do mês): a linha <b>TOTAL</b> traz Presentes e Ausentes do mês (Setembro: 3 e 4). Divida Ausentes ÷ (Presentes + Ausentes + Ausências justificadas).'],
         ['Relatório da Agenda', 'Na lista de agendas, Mais ações → Relatório: resumo do mês com presentes, ausentes e desmarcações.'],
     ], [4.5, 13]),
    ('img', '49-drilldown-ausentes.png', 'Ao clicar em Taxa de Absenteísmo (Setembro/2026): as 4 sessões ausentes, com a data de inclusão do agendamento e a antecedência em dias.'),
    ('img', '24-relatorio-qtd-marcacao.png', 'Relatórios → Agenda - Qtd Marcação (Agenda 2026/SETEMBRO): a linha TOTAL mostra 76 sessões previstas, 3 presentes, 4 ausentes e 69 pendentes (coluna Outras).'),
    ('aviso', 'Sobre o relatório "Agenda - Qtd Marcação": a linha <b>TOTAL soma o mês '
              'inteiro</b>, em todas as páginas (Setembro: 76 sessões, <b>3 presentes, 4 ausentes</b>, '
              '0 ausência justificada), e a coluna <b>Ausência Justificada</b> é separada de Ausente, como no '
              'Dashboard. Atenção: "Qtde. Sessões" continua sendo o número de sessões <b>previstas</b> '
              '(76), não as registradas (7); a coluna "Outras" (69) são as sessões ainda pendentes.'),

    ('h2', 'Dias de Antecedência: o que é e como conferir'),
    ('p', '<b>Antecedência</b> é quanto tempo o agendamento ficou na agenda antes da sessão: são os '
          '<b>dias entre a data em que o agendamento foi incluído no sistema e a data da sessão</b>. '
          'Exemplo: um paciente incluído na agenda em 19/07/2026 e atendido em 20/09/2026 tem <b>63 dias</b> de antecedência. '
          'O card <b>Dias de Antecedência (média)</b> é a média desse número em todas as sessões registradas do período, '
          'e ajuda a saber com quanta folga os pacientes costumam ser agendados. Na coluna <b>Antecedência (dias)</b> das listas, '
          'a conta de cada linha é <b>Data da sessão − Inclusão</b>.'),
    ('p', '<b>Um detalhe importante:</b> a data de inclusão é a do <b>agendamento</b> (a linha da Agenda, que pode ter até 5 sessões), '
          'não a de cada sessão. Por isso as sessões do mesmo agendamento partilham a mesma inclusão, e as sessões mais distantes da inclusão '
          '(por exemplo, a Sessão 5 de um pacote semanal) têm antecedência maior que a Sessão 1. Uma sessão de agendamento incluído no mesmo dia '
          'tem antecedência <b>0</b>, e agendamentos antigos, como o de 293 dias do exemplo, puxam a média para cima.'),
    ('p', '<b>Como conferir:</b> a data de inclusão do agendamento <b>não aparece em outra tela</b> da Agenda, por isso a conferência é feita '
          'nas listas do próprio Dashboard: (1) clique em um card de sessões (por exemplo, Taxa de Absenteísmo ou Taxa de Presença) ou em '
          '<b>Ver sessões</b> para abrir as sessões do período; (2) confira em cada linha que Antecedência = Data − Inclusão; '
          '(3) some a coluna Antecedência e divida pelo número de linhas. <b>Setembro/2026:</b> 293 + 244 + 166 + 63 + 63 + 63 + 0 = 892; '
          '892 ÷ 7 = <b>127,4</b>, igual ao card. O botão Exportar CSV leva a mesma lista (com a coluna Dias de antecedência) para o Excel.'),
    ('img', '50-ver-sessoes-todas.png', 'Ver sessões (Setembro/2026): as 7 sessões registradas, com Inclusão e Antecedência (dias). A média da coluna é o card "Dias de Antecedência (média)".'),

    ('h2', 'Os cards do topo — o que são e como conferir'),
    ('tabelagen', ['Card', 'O que é / como é calculado', 'Como conferir no sistema'],
     [
         ['Sessões Registradas (antes "Total de Sessões")', 'Quantidade de sessões <b>registradas</b> (com data) no período: Presente, Ausente, Ausente-Justificativa e Remarcação.', 'Agenda → Acessar → Filtros → somar as colunas Sessão 1 a 5 por status (exemplo acima).'],
         ['Sessões Passadas do Mês (com e sem marcação)', 'Total das sessões do <b>mês da agenda</b> que já aconteceram: as marcadas (Presente, Ausente, Ausência justificada) mais as que ficaram <b>em branco</b>. É a base dos quatro cards de distribuição ("Presença, ausência e sem marcação"). Sessões futuras, desmarcações e remarcações ficam de fora.', 'Soma dos quatro cards de distribuição (veja a seção "Quanto já foi marcado").'],
         ['Pacientes com Sessão Registrada (antes "Pacientes Atendidos")', 'Pacientes <b>distintos</b> com ao menos uma sessão registrada no período (inclui quem faltou).', 'Na Agenda filtrada (Sessão = PRESENTE/AUSENTE), contar os nomes diferentes da coluna Paciente.'],
         ['Taxa de Presença (das marcadas)', 'Presentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100. Só sessões marcadas; sessões em branco não contam como presença nem como ausência. Passe o mouse no card para ver a dica.', 'Contagens de PRESENTE, AUSENTE e AUSENTE - JUSTIFICATIVA na Agenda (exemplo acima).'],
         ['Taxa de Absenteísmo (só faltas, das marcadas)', 'Ausentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100. Justificadas entram na base, mas não no percentual de faltas.', 'Idem — ver seção anterior.'],
         ['Pacientes Novos', 'Pacientes cuja <b>primeira sessão registrada de toda a história</b> cai dentro do período.', 'Relatórios → Histórico do Paciente (aba Agenda). A lista vem do mais recente para o mais antigo: vá até a <b>última página</b> para ver a primeira sessão.'],
         ['Pacientes Recorrentes', 'Pacientes do período que já tinham sessão registrada <b>antes</b> do início do período.', 'Mesma consulta acima (primeira sessão anterior ao início do período).'],
         ['Dias de Antecedência (média)', 'Média de dias entre a data de inclusão do agendamento e a data da sessão (veja a seção própria acima).', 'O card não abre lista, mas as listas dos cards de sessões e do botão <b>Ver sessões</b> trazem as colunas <b>Inclusão</b> e <b>Antecedência (dias)</b>: some a coluna e divida pelo número de linhas.'],
         ['Ocupação de Horários (antes "Taxa de Ocupação")', 'Horários com paciente ÷ horários disponíveis × 100 (o card mostra, por exemplo, "81 de 108"). Quando há mais de um paciente no mesmo horário e profissional (terapia de grupo), o horário conta uma vez. Capacidade = horários configurados para os profissionais, descontados os feriados. Clique no card para ver a <b>evolução da ocupação dos últimos 6 meses</b>.', 'Agenda → <b>Horários</b> (escolha o profissional) lista os horários semanais/avulsos configurados. A capacidade é a soma desses horários ao longo dos dias do período. Não há tela que já traga o total.'],
     ], [3.0, 7.2, 7.3]),
    ('img', '42-prof-horarios.png', 'Agenda → Horários (Profissional 01, Setembro/2026): em Horários cadastrados, cada dia da semana mostra os horários do profissional; a capacidade do card soma esses horários pelos dias do período.'),
    ('aviso', '<b>Taxa de Ocupação</b>: como só as sessões registradas entram no numerador, a taxa fica '
              'baixa em meses em andamento (7,1% em Setembro, com muitas sessões ainda pendentes). '
              'Férias ou bloqueios de um profissional específico não são descontados da capacidade — só '
              'feriados cadastrados em Configurações → Feriados (isso já aparece no tooltip do card).'),

    ('h2', 'Gráficos'),
    ('tabelagen', ['Gráfico', 'O que mostra', 'Como conferir'],
     [
         ['Sessões Registradas por Status (pizza)', 'Presentes, Ausentes, Ausência Justificada e Remarcações, com a quantidade de sessões escrita em cada fatia. As fatias de Desmarcação foram retiradas: esses status não gravam data e nunca apareciam.', 'Mesmas contagens da Agenda por status (Filtros → Sessão n).'],
         ['Evolução Diária', 'Presentes e Ausentes de cada dia do período.', 'Agenda → Filtros → campo <b>Data</b> (um dia) + Sessão n = PRESENTE/AUSENTE; ou Relatório "Marcação sessão dia" (Agenda → Relatórios).'],
         ['Sessões por Faixa Etária', 'Sessões por idade do paciente <b>na data da sessão</b> (0–10, 11–20, 21–30, 31–40, 41+).', 'Sem tela de conferência; usa a data de nascimento do cadastro do paciente.'],
     ], [4.0, 7.0, 6.5]),
    ('img', '11-graficos.png', 'Gráficos de pizza (status) e de linha (evolução diária).'),

    ('h2', 'Tabelas do Dashboard'),
    ('tabelagen', ['Tabela', 'O que mostra', 'Como conferir'],
     [
         ['Por Profissional', 'Sessões, Presentes e Ausentes de cada profissional.', 'Agenda → Filtros → Profissionais (marque um) + Sessão n; ou relatório Agenda - Qtd Marcação (uma linha por profissional).'],
         ['Por Especialidade', 'Sessões registradas por especialidade.', 'Agenda: a coluna Espec. tem filtro no cabeçalho; combine com Sessão n.'],
         ['Particular x Convênio', 'Sessões particulares × demais (sem marcação de Particular conta como Convênio).', 'Agenda → Filtros → Particular (Sim/Não) + Sessão n.'],
         ['Por Operadora', 'Sessões por convênio/operadora.', 'Agenda: coluna Plano (filtro no cabeçalho) + Sessão n.'],
         ['Por Método / Por Programa', 'Só aparecem se a clínica usa Método/Programa; contam sessões que têm essa informação.', 'Agenda → Filtros → Método (e coluna de programa, se habilitada).'],
         ['Dias e Horários Mais Concorridos', 'Top 10 de dia da semana + horário com mais sessões registradas.', 'Agenda: filtros de cabeçalho <b>Dia</b> e <b>Hora</b> (ou Filtros → Dias) + Sessão n. Lembre: o Dashboard conta sessões; a grade conta linhas.'],
     ], [3.4, 6.6, 7.5]),
    ('img', '12-tabelas-profissional-especialidade.png', 'Tabelas Por Profissional, Por Especialidade, Particular x Convênio e Por Operadora.'),

    ('h2', 'Faturamento por Convênio: de onde vem e como conferir'),
    ('aviso', '<b>Este é o único quadro que não usa a data da sessão.</b> O período filtra a <b>data do '
              'pagamento (baixa)</b> registrado no Financeiro. Uma sessão de um mês pode ser paga em '
              'outro.'),
    ('p', '<b>De onde vem:</b> só entram <b>guias de faturamento</b> (Doc. Faturamento) que já tiveram '
          '<b>baixa</b> em Contas a Receber dentro do período. <b>Valor Faturado</b> = valor da guia '
          'faturada; <b>Valor Recebido</b> = soma das baixas (valor pago) dessa conta. Guias faturadas '
          'sem nenhuma baixa no período não aparecem.'),
    ('img', '43-faturamento-corrigido.png', 'Quadro Faturamento por Convênio (01/01 a 30/09/2026): nos dados de teste não há guia faturada com baixa no período, então o quadro mostra "Nenhum recebimento de guia no período".'),
    ('p', '<b>Como conferir hoje:</b> (1) <b>Doc. Faturamento → Listar</b> (botão "Listar Últimos" ou '
          '"Filtros") mostra as guias: número, paciente, emissão, sessões, status, localização e a coluna '
          'Faturamento; (2) <b>Relatórios → Financeiro - Recebimentos (Contas a Receber)</b>, com '
          '<b>Filtros → Data inicial/final</b> = o período do Dashboard, lista as baixas (data, forma, '
          'valor original, valor pago) com o total no rodapé.'),
    ('p', '<b>Como ler o quadro:</b> cada linha é uma operadora, com o <b>Valor Faturado</b> das guias que tiveram baixa no período e o <b>Valor Recebido</b> dessas baixas. '
          'Nos dados de teste usados neste manual não há guia faturada com baixa entre 01/01 e 30/09/2026, por isso o quadro aparece vazio; '
          'quando houver, o total da linha deve ser igual à soma das baixas da guia no relatório Financeiro - Recebimentos.'),
    ('aviso', '<b>Correção realizada nesta revisão:</b> o quadro estava somando o valor faturado da guia '
              '<b>uma vez para cada baixa</b> (uma guia de R$ 1.223,00 com 3 baixas aparecia como '
              'R$ 3.669,00). Já corrigido: agora cada guia é contada uma única vez. <b>Conferência por operadora:</b> '
              'o relatório <b>Financeiro - Recebimentos</b> agora tem a coluna e o filtro <b>Operadora</b> '
              '(pela guia faturada), e o <b>Relatório Guia Faturamento</b> tem a opção <b>Agrupar por Operadora</b>.'),

    ('h2', 'Previsto no mês da agenda: sessões previstas, passadas sem marcação e desmarcadas'),
    ('p', 'Logo abaixo do aviso, uma faixa de quatro cards mostra o <b>previsto no mês da agenda</b>: <b>Sessões Previstas</b> '
          '(soma das sessões de todos os agendamentos do mês), <b>Sessões passadas sem marcação</b> (sessões cuja data já passou e que '
          'continuam em branco, com o percentual entre parênteses), '
          '<b>Desmarcadas pelo Paciente</b> e <b>Desmarcadas pelo Profissional</b>. Esses números vêm do status de cada sessão '
          'do agendamento, e por isso não dependem de haver uma data gravada.'),
    ('img', '48-dashboard-previstas.png', 'Exemplo (Setembro/2026): 76 sessões previstas, 69 em branco, 0 desmarcadas pelo paciente e 0 pelo profissional. A imagem é do layout anterior, em que o segundo card se chamava "Sessões Pendentes (sem marcação)"; hoje ele se chama "Sessões passadas sem marcação" e mostra também o percentual.'),
    ('aviso', 'Cuidados: (1) esses quatro cards são sempre por <b>mês da agenda</b>; se o período informado não for de meses '
              'fechados (por exemplo, 10 a 20 de setembro), eles mostram o mês inteiro, e a tela avisa isso. '
              '(2) Como conferir: Sessões Previstas = coluna "Qtde. Sessões" do relatório Agenda - Qtd Marcação (76 em Setembro). (3) Sessões Previstas e Sessões Registradas nem sempre fecham exatamente com as '
              'sem marcação, porque remarcações e lançamentos fora do dia previsto entram de forma diferente (em Setembro fecha: 69 em branco + '
              '7 registradas = 76 previstas). Use como referência, não como igualdade contábil. '
              '(4) Só contam como "sem marcação" as sessões cuja data <b>já passou</b>; sessões futuras em branco não entram. '
              'No sistema, a situação em branco ("Selecione") e a antiga opção "****" são a mesma coisa: sem marcação; a opção "****" deixou de existir na tela da sessão e as sessões antigas passaram a aparecer em branco.'),

    ('h2', 'Quanto já foi marcado: presença, ausência e sem marcação (somam 100%)'),
    ('p', 'As taxas de presença e de absenteísmo olham só as sessões que já foram marcadas. Para você saber <b>quanto da agenda passada ainda '
          'está sem marcação</b>, logo abaixo das taxas o Dashboard mostra o bloco <b>Presença, ausência e sem marcação</b>, com quatro cards que '
          '<b>somam 100%</b>: <b>Presentes</b>, <b>Ausentes</b>, <b>Ausências justificadas</b> e <b>Sem marcação</b>, cada um com o percentual e a quantidade '
          '(por exemplo, "6 de 57"). A base é o card <b>Sessões Passadas do Mês</b>: as sessões do mês da agenda que já foram marcadas ou cuja data já passou '
          '(sessões futuras ficam de fora; desmarcações e remarcações também). Clicar em Presentes ou Ausentes abre a lista das sessões.'),
    ('tabelagen', ['Exemplo (uma clínica em Outubro/2026)', 'Sessões', '% das passadas'],
     [
         ['Presentes', '6', '10,5%'],
         ['Ausentes', '1', '1,8%'],
         ['Ausências justificadas', '0', '0%'],
         ['Sem marcação', '50', '87,7%'],
         ['Total de sessões passadas', '57', '100%'],
     ], [8.0, 4.0, 5.5]),
    ('p', 'Neste exemplo, a Taxa de Presença do topo mostra <b>85,7%</b> (6 de 7 sessões marcadas), mas só <b>12,3%</b> das sessões passadas '
          'estão marcadas. Por isso, quando <b>menos de 50%</b> das sessões passadas do mês estão marcadas, aparece um <b>aviso amarelo</b> logo abaixo das taxas: '
          '"Só X% das sessões passadas do mês da agenda estão marcadas (N de M). As taxas de presença e de absenteísmo acima valem só para essas sessões e podem não representar a clínica."'),
    ('aviso', 'Como usar: antes de tirar conclusões da Taxa de Presença, confira o bloco <b>Presença, ausência e sem marcação</b>. Se a maior parte está em '
              '<b>Sem marcação</b>, peça à recepção ou aos profissionais para registrar Presente/Ausente na Agenda. Se, ao contrário, quase tudo está como '
              '<b>Presente</b> e quase nada como Ausente, vale conferir se as marcações estão sendo feitas uma a uma, e não em lote no fim do mês.'),
    ('h2', 'Card "Agendamentos com sessões diferentes do esperado"'),
    ('p', 'Abaixo dos cards do previsto no mês aparece um card que mostra <b>quantos agendamentos semanais têm uma quantidade de sessões diferente da esperada para o mês</b>, '
          'no formato "X de Y agendamentos semanais (Z%)". A quantidade esperada é o número de vezes que o dia da semana do agendamento ocorre no mês, '
          '<b>descontando os feriados cadastrados</b> pela clínica. Abaixo do número o card separa os que têm <b>sessões a menos</b> '
          '(informando quantos têm só 1 sessão e quantos têm 2 ou mais) e os que têm <b>sessões a mais</b>.'),
    ('aviso', '<b>Por que há tantos?</b> A agenda de um mês é criada copiando a do mês anterior, com a mesma quantidade de sessões. Como um mês tem 4 e outro 5 ocorrências do mesmo '
              'dia da semana (por exemplo, 5 segundas), a diferença aparece sem ser um erro de cadastro. Os agendamentos de <b>1 sessão</b> costumam ser marcações pontuais, e não erro. '
              'Quando o período é de um único mês, o card traz o atalho <b>Ver e ajustar</b>, que abre a tela Divergência Sessões desse mês (veja o manual Divergências de Sessão e Fechar mês da Agenda).'),
    ('h2', 'Como ver quais sessões compõem cada número (novo)'),
    ('p', 'Cada número do Dashboard pode ser aberto para mostrar <b>as sessões que o formam</b>. Clique em um dos cards '
          '(Sessões Registradas, Pacientes, Taxa de Presença, Taxa de Absenteísmo), em uma linha das tabelas Por '
          'Profissional, Por Especialidade ou Por Operadora, ou em Particular / Convênio. Para ver todas as sessões do '
          'período, use o botão <b>Ver sessões</b> ao lado de Buscar. A lista usa exatamente o mesmo critério do painel, '
          'então o total da lista é sempre igual ao número clicado.'),
    ('img', '44-dashboard-drilldown.png', 'Ao clicar em Taxa de Presença (Setembro/2026): as 3 sessões presentes, com paciente, profissional, especialidade, operadora, data de inclusão e dias de antecedência.'),
    ('h2', 'Listas de conferência dos demais cards'),
    ('p', 'Os cards que não são sessões também abrem uma lista, com o mesmo critério do painel: '
          '<b>Pacientes Novos</b> e <b>Pacientes Recorrentes</b> (paciente, data da primeira sessão de toda a história e '
          'sessões no período), <b>Taxa de Ocupação</b> (cada horário de profissional que compõe a capacidade, com data, dia '
          'da semana, profissional, horário e se é fixo ou avulso) e as linhas do quadro <b>Faturamento por Convênio</b> '
          '(uma linha por conta a receber, com quantidade de guias, valor faturado e valor recebido no período).'),
    ('img', '45-drilldown-novos.png', 'Pacientes Novos (Setembro/2026): 1 paciente, cuja primeira sessão de toda a história cai dentro do período.'),
    ('img', '46-drilldown-capacidade.png', 'Taxa de Ocupação: a lista tem 99 linhas, uma para cada horário disponível; esse é o denominador da taxa (7 de 99).'),
    ('aviso', 'Como conferir: o número de linhas de cada lista (mostrado no título) deve ser igual ao número do card. '
              'Se algum horário da capacidade não deveria contar (por exemplo, um profissional em férias), ele aparece na lista '
              'e pode ser identificado ali.'),
    ('p', 'Use o botão <b>Exportar CSV</b> para levar a lista ao Excel. Colunas: Data, Sessão, Paciente, Idade, Profissional, '
          'Especialidade, Operadora, Particular, Método, Programa, Status, Data de inclusão e Dias de antecedência. '
          'A coluna Dias de antecedência é a que permite conferir o card "Dias de Antecedência (média)".'),

    ('h2', 'Evolução de presenças e ausências por agenda (novo)'),
    ('p', 'Abaixo dos gráficos do período existe o quadro <b>Evolução de Presenças e Ausências por Agenda</b>. Ele <b>não depende do período</b> escolhido acima: usa uma janela própria '
          '(os últimos meses ou semanas) para mostrar se a presença está melhorando ou piorando ao longo do tempo.'),
    ('tabelagen', ['Opção', 'O que faz'],
     [['Periodicidade', '<b>Mensal</b> (uma coluna por mês de agenda) ou <b>Semanal</b> (uma coluna por semana).'],
      ['Últimos', 'Quantos períodos mostrar: 3, 6, 12 ou 24 meses (ou o equivalente em semanas).'],
      ['Agrupar por', 'Geral, Especialidade, Particular / Convênio, Operadora, Método, Programa ou Profissional. Com um agrupamento, o gráfico traz uma linha por grupo (os maiores) e a tabela traz todos.'],
      ['Indicador', '<b>Taxa de presença</b>, <b>Taxa de ausência (só faltas)</b> ou <b>Taxa de ausência (com justificadas)</b>.']],
     [4, 14]),
    ('img', 'E01-evolucao-geral.png', 'Evolução mensal da taxa de presença (Geral): linha do tempo e tabela, com a variação em pontos percentuais (p.p.) em relação ao período anterior.'),
    ('p', 'Cada célula da tabela mostra a taxa do período e, embaixo, a <b>variação em pontos percentuais</b> (seta verde quando melhora, vermelha quando piora). '
          'Um asterisco (*) marca o período em andamento, cuja taxa ainda é <b>parcial</b>. As taxas usam só as sessões com <b>desfecho registrado</b> (presente, ausente e ausência justificada): '
          'desmarcadas e sem status ficam de fora. <b>Clique em uma célula</b> para ver as sessões que a compõem.'),
    ('img', 'E02-evolucao-especialidade.png', 'Mesma evolução agrupada por Especialidade: uma linha por grupo.'),
    ('img', 'E03-evolucao-semanal.png', 'Periodicidade Semanal: uma coluna por semana, útil para acompanhar a rotina de perto.'),
    ('aviso', 'Períodos sem sessões com desfecho aparecem com um traço (-). Isso não significa 0% de presença: significa que não houve dado para calcular.'),

    ('h2', 'Evolução da ocupação de horários'),
    ('p', 'Ao clicar no card <b>Ocupação de Horários</b>, abre a janela <b>Evolução da ocupação de horários — últimos 6 meses</b>, com o gráfico da ocupação e uma tabela por mês: <b>horários ocupados</b>, '
          '<b>disponíveis</b>, <b>ocupação</b> e a variação em pontos percentuais (e, entre parênteses, a variação relativa) em relação ao <b>mês anterior</b> e ao <b>primeiro mês</b> da série. '
          'Serve para ver se a agenda está enchendo ou esvaziando. Meses sem agenda aparecem com 0 horários.'),
    ('img', 'N05b-ocupacao-historico.png', 'Evolução da ocupação de horários: gráfico e tabela com a variação em pontos percentuais.'),

    ('h2', 'Apurar operadoras (faturamento por convênio)'),
    ('p', 'No quadro <b>Faturamento por Convênio</b> (por data de recebimento, não por data da sessão), o botão <b>Apurar operadoras</b> abre a apuração do faturamento por operadora da competência. '
          'O quadro mostra, por operadora, o <b>valor faturado</b> e o <b>valor recebido</b> das guias recebidas no período; sem recebimento de guia, aparece "Nenhum recebimento de guia no período".'),
    ('img', 'N10-faturamento.png', 'Tabelas do final da tela e o quadro Faturamento por Convênio, com o botão Apurar operadoras.'),

    ('h2', 'Quadro resumo: onde conferir cada informação'),
    ('tabelagen', ['Informação do Dashboard', 'Onde conferir', 'Observação'],
     [
         ['Sessões Registradas, Presentes, Ausentes, Taxas', 'Agenda → Acessar → Filtros (Sessão 1 a 5)', 'Somar as 5 colunas; repetir por mês.'],
         ['Por profissional / status', 'Relatórios → Agenda - Qtd Marcação', 'TOTAL do mês inteiro; "Ausência Justificada" em coluna própria.'],
         ['Cards/contagens de um mês', 'Relatórios → Relatório Agenda (Agenda → botão Relatório)', 'Mostra Presentes/Ausentes/desmarcações do mês da agenda.'],
         ['Presença de um dia', 'Relatórios → Presença Diária (por data de marcação)', 'A data é a do <b>registro</b> da marcação, não a da sessão.'],
         ['Pacientes Novos/Recorrentes', 'Relatórios → Histórico do Paciente → aba Agenda', 'Ir à última página para ver a 1ª sessão.'],
         ['Taxa de Ocupação (capacidade)', 'Agenda → Horários', 'Somar horários × dias; descontar feriados.'],
         ['Faturamento por Convênio', 'Doc. Faturamento → Listar + Relatórios → Financeiro - Recebimentos', 'Sem agrupamento por operadora.'],
         ['Taxa de Absenteísmo', 'Card → lista Ausentes; Agenda → Filtros; Relatório Agenda - Qtd Marcação', 'Ausentes ÷ (Presentes + Ausentes).'],
         ['Dias de Antecedência', 'Dashboard → lista de um card de sessões ou Ver sessões', 'Colunas Inclusão e Antecedência (dias); média = soma ÷ nº de linhas. Não há outra tela com a data de inclusão.'],
         ['Faixa etária', '— (sem tela)', 'Idade calculada na data da sessão.'],
     ], [5.0, 7.0, 5.5]),

    ('h2', 'Diferenças entre o Dashboard e as telas da Agenda'),
    ('tabelagen', ['Ponto', 'Dashboard', 'Telas da Agenda / relatórios'],
     [
         ['Período', 'Intervalo livre de datas (data da sessão).', 'Um mês de Agenda por vez.'],
         ['O que conta', 'Sessões com data registrada (Presente, Ausente, Justificada, Remarcação).', 'Agenda mostra todas as linhas; "Qtd Marcação" conta sessões previstas.'],
         ['Ausente', 'Só status AUSENTE.', 'Qtd Marcação separa AUSENTE e Ausência Justificada.'],
         ['Totais', 'Do período inteiro.', 'Qtd Marcação: TOTAL do período inteiro.'],
     ], [3.0, 7.0, 7.5]),
    ('aviso', 'Previsão de melhorias: foi elaborado um plano para criar relatórios que permitam conferir '
              'todos os números do Dashboard diretamente (sessões por período, pacientes novos, '
              'capacidade e faturamento por convênio), além de decidir se o Dashboard deve passar a contar '
              'também as sessões agendadas e desmarcadas. Enquanto isso, use os caminhos acima.'),
]

render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Dashboard_Agenda.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Dashboard_Agenda_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, 'Documentacao_Dashboard_Agenda.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
