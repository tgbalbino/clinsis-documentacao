# -*- coding: utf-8 -*-
"""v2.0 (13/12/2026): forma Por sessão / Por paciente (planos), valor por tipo de marcação, detalhamento no sintético,
desmarcações cobradas quando marcadas no filtro e exemplo de outubro/2026. Reescreve os blocos do doc.py e o narracoes.json."""
import io, json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, 'doc.py')
s = io.open(p, encoding='utf-8').read()

s = re.sub(r'VERSAO = .*', 'VERSAO = "2.0"', s)
s = re.sub(r'DATA = .*', 'DATA = "13/12/2026"', s)
s = re.sub(r'SUBTITULO = .*', "SUBTITULO = \"Calcular e gerar a cobrança do mês dos pacientes particulares, por sessão ou por plano\"", s)

a, b = s.index('INTRO = ('), s.index('RODAPE = (')
s = s[:a] + '''INTRO = ('Cobrança de Paciente calcula, a partir dos atendimentos particulares do mês, quanto cada paciente deve '
         'pagar e gera a Conta a Receber correspondente, sem lançar uma conta manual por paciente. A especialidade '
         'pode cobrar <b>por sessão</b> (valor da Tabela de Valores para Cobrança) ou <b>por paciente</b> (valor do '
         'plano escolhido para ele).')
''' + s[b:]

blocos = r"""blocks = [
    ('h2', 'Por sessão ou por paciente'),
    ('p', 'Em <b>Tabelas Aux. → Especialidade</b>, o campo <b>Forma de cálculo</b> define como cada especialidade '
          'é cobrada. A mesma forma vale para o pagamento do profissional.'),
    ('tabelagen', ['Forma de cálculo', 'Como o valor é calculado', 'De onde vem o valor'], [
        ('Por sessão', 'Cada sessão do mês que entra no filtro é uma unidade a cobrar.', 'Tabelas Aux. → Tab. Cobrança'),
        ('Por paciente', 'O paciente é cobrado uma única vez no mês, independentemente do número de sessões.', 'Plano (serviço) escolhido para o paciente'),
    ], [3.4, 8.4, 5.2]),
    ('img', '21-especialidade-forma-calculo.png', 'Lista de especialidades com a coluna Forma de cálculo. No exemplo, Jiu Jitsu é "Por paciente".'),

    ('h2', 'Configuração para cobrança por sessão: Tab. Cobrança'),
    ('p', 'Em <b>Tabelas Aux. → Tab. Cobrança</b> ficam os valores por sessão, em três abas:'),
    ('tabela', [
        ('Aba Especialidade', 'Valor padrão por sessão de cada especialidade, para quem não tem valor específico.', 'ConfigCobrancaEspecPagtoController.cs'),
        ('Aba Profissional', 'Valor específico por Profissional e Especialidade, que sobrepõe o padrão.', 'ConfigCobrancaProfEspecPagtoController.cs'),
        ('Aba Operadora', 'Valores por operadora de convênio.', 'ConfigCobrancaRepository.cs'),
    ]),
    ('img', '00-cobranca-config-especialidade.png', 'Aba Especialidade, com a coluna Tipo de Marcação.'),
    ('p', 'O botão <b>+</b> cria um valor específico para um <b>tipo de marcação</b> (por exemplo, um preço diferente '
          'para Avaliação). A linha "Todos os tipos" continua valendo para os demais. O tipo <b>Retorno</b>, quando '
          'habilitado na clínica, não é cobrado.'),
    ('img', '20-config-valor-por-tipo.png', 'Nova linha de valor para o tipo Avaliação, antes de salvar.'),
    ('img', '01-cobranca-config-profissional.png', 'Aba Profissional: valores específicos por especialidade.'),
    ('img', '02-cobranca-config-operadora.png', 'Aba Operadora: valores por convênio.'),
    ('aviso', 'O campo <b>Valor Social</b> fica salvo no cadastro, mas <b>não é usado no cálculo da cobrança</b>: '
              'o relatório sempre soma pelo campo "Valor".'),

    ('h2', 'Configuração para cobrança por paciente: planos'),
    ('p', 'Cada plano é um <b>serviço</b> em <b>Tabelas Aux. → Serviços</b> (ex.: Jiu Trimestral, Jiu Semestral), com '
          'o seu preço. Em <b>Especialidades relacionadas</b>, marque as especialidades que usam o plano. Sem esse '
          'vínculo, o serviço não é oferecido como plano no relatório.'),
    ('img', '22-servicos-lista.png', 'Serviços com o preço e as especialidades relacionadas.'),
    ('img', '23-servico-especialidades.png', 'Cadastro do plano "Jiu Semestral", vinculado à especialidade Jiu Jitsu.'),

    ('h2', 'Relatório de Cobrança de Paciente (sintético)'),
    ('p', 'Em <b>Relatórios → Cobrança de Paciente</b> (sintético), clique em <b>Filtros</b>, escolha a <b>Agenda</b> '
          '(mês/ano), marque os Status de sessão que entram na cobrança e clique em <b>Filtrar</b>. Só entram '
          'agendamentos <b>Particulares</b>. A coluna Sessões da lista mostra as <b>unidades a cobrar</b>.'),
    ('img', '03-sintetico-inicial.png', 'Tela inicial do relatório sintético.'),
    ('img', '04-sintetico-filtro-preenchido.png', 'Filtro com a Agenda de Outubro/2026.'),
    ('img', '05-sintetico-resultado.png', 'Resultado do exemplo: 6 pacientes, 8 unidades a cobrar, R$ 290,00.'),

    ('h2', 'Detalhamento e escolha do plano'),
    ('p', 'A seta em <b>Detalhes</b> abre as linhas do paciente: profissional, especialidade, forma, plano, sessões, '
          'unidades a cobrar, valor unitário e valor a receber. Nas linhas <b>Por paciente</b>, escolha o plano em '
          '<b>Plano/serviço</b>. A escolha fica gravada para o paciente e a especialidade e volta nos próximos meses.'),
    ('img', '24-detalhe-plano.png', 'Detalhe do "Paciente 0002": 4 sessões, 1 unidade a cobrar, plano Jiu Semestral.'),
    ('tabelagen', ['Aviso na tela', 'O que significa'], [
        ('Plano pendente', 'Falta escolher o plano. O paciente não pode ser selecionado para gerar a conta.'),
        ('Conferência OK', 'O detalhamento soma o mesmo número e o mesmo valor da linha do paciente.'),
        ('Divergência (amarelo)', 'Hoje aparece também quando há sessões previstas que não entram na cobrança, mesmo com o '
                                  'valor igual. Confira pelas colunas Unidades a cobrar e Valor a receber.'),
    ], [4.0, 13.0]),
    ('p', 'O plano gravado também pode ser consultado no cadastro do paciente, na aba <b>Planos / Cobrança</b>.'),

    ('h2', 'Quais sessões entram na cobrança: o filtro de Status'),
    ('p', 'O sistema olha sessão por sessão e só cobra as que estão em um dos status marcados. Ao abrir o filtro, '
          'todos vêm marcados.'),
    ('img', '13-filtro-status-todos.png', 'Lista de Status do filtro, com todos marcados.'),
    ('tabelagen', ['Status da sessão', 'Se estiver marcado no filtro, a sessão é cobrada?'], [
        ('PRESENTE', 'Sim.'),
        ('AUSENTE / AUSENTE - JUSTIFICATIVA', 'Sim. Desmarque se a clínica não cobra faltas.'),
        ('REMARCAÇÃO', 'Sim.'),
        ('PAC. DESMARCOU / PRO. DESMARCOU', 'Sim, inclusive as de data futura. Desmarque se a clínica não cobra desmarcações.'),
        ('Sessão sem marcação', 'Nunca.'),
    ], [5.8, 11.2]),
    ('aviso', 'As <b>desmarcações agora são cobradas quando marcadas no filtro</b>, e elas vêm marcadas por padrão. '
              'Se a clínica não cobra desmarcação, desmarque os dois status antes de gerar as contas.'),
    ('p', '<b>Exemplo (Outubro/2026, ambiente de testes):</b>'),
    ('tabelagen', ['Status marcados', 'Unidades a cobrar', 'Valor a receber'], [
        ('Todos (padrão da tela)', '8', 'R$ 290,00'),
        ('Somente PRESENTE', '5', 'R$ 215,00'),
        ('Somente AUSENTE + AUSENTE - JUSTIFICATIVA', '4', 'R$ 190,00'),
        ('Somente PAC. DESMARCOU + PRO. DESMARCOU', '3', 'R$ 165,00'),
    ], [9.0, 4.0, 4.0]),
    ('img', '15-filtro-status-somente-presente.png', 'Para cobrar só atendimentos realizados: "Limpar" e marque apenas PRESENTE.'),
    ('img', '16-sintetico-somente-presente.png', 'Somente PRESENTE: 5 unidades, R$ 215,00.'),
    ('img', '17-sintetico-somente-ausentes.png', 'Somente as ausências: 4 unidades, R$ 190,00.'),
    ('img', '25-sintetico-somente-desmarcacoes.png', 'Somente as desmarcações: 3 unidades, R$ 165,00.'),
    ('p', 'Na forma <b>Por paciente</b>, basta uma sessão em um status marcado para o plano ser cobrado uma vez.'),

    ('h2', 'Gerando a Conta a Receber'),
    ('p', 'Marque os pacientes e clique em <b>Gerar Conta a Receber</b>. Informe Data de Vencimento (mínimo hoje + 5 '
          'dias), Plano de Contas e Centro de Custo, todos obrigatórios, e confirme em <b>Sim / Gerar</b>.'),
    ('img', '06-sintetico-linha-selecionada.png', 'Paciente selecionado na lista.'),
    ('img', '07-sintetico-modal-gerar-preenchido.png', 'Janela "Gerar conta a receber".'),
    ('img', '08-sintetico-apos-gerar.png', 'Aviso "Contas a receber geradas com sucesso".'),
    ('aviso', 'A conta usa o valor que está na tela, calculado com os Status marcados naquele momento. <b>Confira o '
              'filtro antes de gerar.</b> Depois de gerada, a conta não muda se o filtro for alterado.'),

    ('h2', 'Onde a conta gerada aparece'),
    ('p', 'A conta vai para <b>Contas a Receber</b> com o paciente, o Plano de Contas, o Centro de Custo e o valor. '
          'Ela nasce <b>Em Aberto</b>: o recebimento é lançado depois, dando baixa quando o dinheiro entrar.'),
    ('img', '09-conta-a-receber-gerada-pela-cobranca.png', 'Conta gerada pela cobrança, com situação "Aberto".'),

    ('h2', 'Relatório analítico'),
    ('p', 'O relatório de Cobrança de Paciente <b>analítico</b> mostra uma linha por Paciente, Profissional e '
          'Especialidade, com Forma, Plano/serviço, Sessões, Unidades a cobrar e valores. É a tela de conferência '
          'antes de gerar a cobrança; a geração é feita pelo sintético.'),
    ('img', '10-analitico-inicial.png', 'Tela inicial do relatório analítico.'),
    ('img', '11-analitico-resultado.png', 'Outubro/2026: 32 sessões, 8 unidades a cobrar, R$ 290,00, o mesmo total do sintético.'),

    ('h2', 'Proteção contra cobrança em duplicidade'),
    ('p', 'Depois que a conta é gerada para um paciente naquela Agenda, o relatório mostra <b>"Conta a receber '
          'gerada"</b> e esconde a seleção dele. Ele só volta a ser selecionável se a conta for cancelada.'),
    ('img', '12-sintetico-com-cobrancas-ja-geradas.png', 'Paciente já cobrado, sem a caixa de seleção.'),
]

"""
a, b = s.index('blocks = ['), s.index('render_pdf(blocks')
s = s[:a] + blocos + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)

N = [
 ('00-cobranca-config-especialidade.png', 'Cobrança de Paciente calcula, a partir dos atendimentos particulares do mês, quanto cada paciente deve pagar. Os valores por sessão ficam em Tabelas Auxiliares, Tabela de Cobrança, por especialidade, por profissional ou por operadora. O Valor Social fica salvo, mas não entra no cálculo.'),
 ('20-config-valor-por-tipo.png', 'O botão de mais cria um valor específico para um tipo de marcação, como a Avaliação. Os demais tipos continuam com o valor geral.'),
 ('21-especialidade-forma-calculo.png', 'A especialidade define a forma de cálculo. Por sessão, cada sessão é cobrada. Por paciente, o paciente é cobrado uma única vez no mês, pelo valor do plano.'),
 ('23-servico-especialidades.png', 'Cada plano é um serviço, com o seu preço. Marque as especialidades relacionadas. Sem esse vínculo, o plano não aparece no relatório.'),
 ('05-sintetico-resultado.png', 'No relatório sintético, escolha a Agenda do mês, os status de sessão e clique em Filtrar. A lista mostra, por paciente, as unidades a cobrar e o valor a receber.'),
 ('24-detalhe-plano.png', 'A seta de detalhes abre as linhas do paciente. Na cobrança por paciente, escolha o plano: a escolha fica gravada para os próximos meses. O aviso amarelo de divergência também aparece quando há sessões que não entram na cobrança; confira pelas unidades a cobrar e pelo valor.'),
 ('13-filtro-status-todos.png', 'O filtro de Status define o que é cobrado, e todos vêm marcados. Atenção: as desmarcações, do paciente ou do profissional, agora são cobradas quando marcadas. Se a clínica não cobra desmarcação, desmarque antes de gerar.'),
 ('16-sintetico-somente-presente.png', 'No exemplo de outubro, com todos os status, são duzentos e noventa reais. Marcando apenas Presente, o total cai para duzentos e quinze reais.'),
 ('07-sintetico-modal-gerar-preenchido.png', 'Para cobrar, marque os pacientes e clique em Gerar Conta a Receber. Informe o vencimento, o plano de contas e o centro de custo. Quem está com plano pendente não pode ser selecionado.'),
 ('08-sintetico-apos-gerar.png', 'As contas são geradas na hora, com o aviso de sucesso.'),
 ('09-conta-a-receber-gerada-pela-cobranca.png', 'Em Contas a Receber, a conta aparece em aberto. A baixa é feita quando o pagamento entrar.'),
 ('11-analitico-resultado.png', 'O relatório analítico detalha por paciente, profissional e especialidade, e serve para conferir antes de gerar.'),
 ('12-sintetico-com-cobrancas-ja-geradas.png', 'Rodar o relatório de novo não duplica a cobrança: quem já teve a conta gerada aparece marcado e não pode ser selecionado.'),
]
json.dump([{'audio': '%02d.wav' % i, 'imagem': img, 'texto': t} for i, (img, t) in enumerate(N, 1)],
          io.open(os.path.join(BASE, 'narracoes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
