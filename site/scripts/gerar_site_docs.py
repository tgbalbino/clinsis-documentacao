# -*- coding: utf-8 -*-
"""Gera o site MkDocs a partir das pastas de Documentacao-Entrega."""
import os
import re
import shutil

ENTREGA = r"C:\Projetos\W_Clinica\Documentacao-Entrega"
SITE = os.path.join(ENTREGA, "site")
DOCS = os.path.join(SITE, "docs")

# (pasta_origem, categoria, slug_categoria, titulo_curto_menu)
ROTINAS = [
    ("Manual-Base-ClinSis", "Base", "introducao", "Manual Base do ClinSis"),

    ("Consultorio/1-Preparar-a-Agenda", "Consultório", "consultorio", "1. Preparar a Agenda"),
    ("Consultorio/2-Agendar-e-Marcar-Presenca", "Consultório", "consultorio", "2. Agendar e Marcar Presença"),
    ("Consultorio/3-Receber-o-Pagamento", "Consultório", "consultorio", "3. Receber o Pagamento"),

    ("Cadastro-de-Especialidades", "Cadastros Gerais", "cadastros", "Cadastro de Especialidades"),
    ("Cadastro-de-Servicos", "Cadastros Gerais", "cadastros", "Cadastro de Serviços"),

    ("Checkin", "Agenda e Atendimento", "agenda", "Checkin de Paciente"),
    ("Recebimento-na-Agenda", "Agenda e Atendimento", "agenda", "Recebimento na Agenda"),
    ("Totem-de-Checkin", "Agenda e Atendimento", "agenda", "Totem de Check-in"),
    ("Painel-de-Chegada", "Agenda e Atendimento", "agenda", "Painel de Chegada (TV)"),
    ("Responsaveis-do-Paciente", "Agenda e Atendimento", "agenda", "Responsáveis do Paciente"),
    ("Revisao-Cadastral", "Agenda e Atendimento", "agenda", "Revisão Cadastral de Pacientes"),
    ("WhatsApp", "Agenda e Atendimento", "agenda", "WhatsApp - lembretes e confirmações"),
    ("Efetividade-WhatsApp", "Agenda e Atendimento", "agenda", "Efetividade do Aviso por WhatsApp"),
    ("Dashboard-de-Agenda", "Agenda e Atendimento", "agenda", "Dashboard de Agenda"),
    ("Divergencias-e-Fechamento-do-Mes", "Agenda e Atendimento", "agenda", "Divergências de Sessão e Fechar Mês"),

    ("Layout-de-Contrato", "Contrato", "contrato", "Layout de Contrato"),
    ("Contrato", "Contrato", "contrato", "Contrato (sem assinatura digital)"),
    ("Contrato-D4Sign", "Contrato", "contrato", "Contrato com Assinatura Digital (D4Sign)"),

    ("Prontuario-Configuracao", "Prontuário", "prontuario", "Prontuário — Configuração (Tipos, Alíneas e Textos padrão)"),
    ("Prontuario-Uso", "Prontuário", "prontuario", "Prontuário — Uso pelo Profissional"),
    ("Prontuario-Auditoria", "Prontuário", "prontuario", "Prontuário — Auditoria e Relatórios"),

    ("Area-do-Profissional", "Área do Profissional", "area-do-profissional", "Manual da Área do Profissional"),

    ("Tabela-de-Precos-Cobranca", "Cobrança e Pagamento", "cobranca-pagamento", "Tabela de Valores para Cobrança"),
    ("Tabela-de-Precos-Pagamento", "Cobrança e Pagamento", "cobranca-pagamento", "Tabela de Valores para Pagamento"),
    ("Previsao-de-Faturamento", "Cobrança e Pagamento", "cobranca-pagamento", "Previsão de Faturamento da Agenda"),
    ("Cobranca-de-Paciente", "Cobrança e Pagamento", "cobranca-pagamento", "Cobrança de Paciente"),
    ("Pagamento-de-Profissionais", "Cobrança e Pagamento", "cobranca-pagamento", "Pagamento de Profissionais"),

    ("Cadastro-Plano-de-Contas", "Financeiro", "financeiro", "Cadastro de Plano de Contas"),
    ("Cadastro-Centro-de-Custo", "Financeiro", "financeiro", "Cadastro de Centro de Custo"),
    ("Conta-Financeira", "Financeiro", "financeiro", "Cadastro de Conta Financeira"),
    ("Contas-Recorrentes", "Financeiro", "financeiro", "Contas Recorrentes"),
    ("Contas-a-Pagar", "Financeiro", "financeiro", "Contas a Pagar"),
    ("Contas-a-Receber", "Financeiro", "financeiro", "Contas a Receber"),
    ("Movimentos-Financeiros", "Financeiro", "financeiro", "Movimentos Financeiros"),
    ("Modulo-de-Caixa", "Financeiro", "financeiro", "Módulo de Caixa"),
    ("Conciliacao-Bancaria-OFX", "Financeiro", "financeiro", "Conciliação Bancária (OFX)"),
    ("Liquidacao-Financeira-Cheque-e-Cartao", "Financeiro", "financeiro", "Controle de Cheques e Liquidação Financeira"),
    ("Estorno-de-Baixas", "Financeiro", "financeiro", "Estorno de Baixas (Contas a Receber e a Pagar)"),
    ("Dashboard-Financeiro-e-Fluxo-Caixa", "Financeiro", "financeiro", "Dashboard Financeiro e Fluxo de Caixa"),]

# Links do YouTube: preencha aqui quando os vídeos forem publicados.
# Chave = pasta de origem; valor = url do vídeo com legenda (str) ou (url_com_legenda, url_sem_legenda)
YOUTUBE_LINKS = {
    "Consultorio/1-Preparar-a-Agenda": "https://youtu.be/7m-1uadm_VM",
    "Consultorio/2-Agendar-e-Marcar-Presenca": "https://youtu.be/bwHALupZftE",
    "Consultorio/3-Receber-o-Pagamento": "https://youtu.be/Mm7l_k6n0GE",
    "Manual-Base-ClinSis": "https://youtu.be/cDTCb8adTNM",
    "Recebimento-na-Agenda": "https://youtu.be/qHvfqYF1ZMA",
    "Cadastro-Plano-de-Contas": "https://youtu.be/jZkdIyZXQTM",
    "Cadastro-Centro-de-Custo": "https://youtu.be/68zVUYeLPrw",
    "Conta-Financeira": "https://youtu.be/ZREoGP_8RwU",
    "Cadastro-de-Especialidades": "https://youtu.be/lJr1UtTedVs",
    "Cadastro-de-Servicos": "https://youtu.be/wgygSlWW4OM",
    "Tabela-de-Precos-Cobranca": "https://youtu.be/k0ZfuCo2EUE",
    "Tabela-de-Precos-Pagamento": "https://youtu.be/EY520AJWIpQ",
    "Prontuario-Configuracao": "https://youtu.be/zdvuSXefifs",
    "Layout-de-Contrato": "https://youtu.be/Z9IRphNGDxQ",
    "Modulo-de-Caixa": "https://youtu.be/HMPTVsco6S4",
    "Contas-a-Receber": "https://youtu.be/nMUUcTRMFX4",
    "Contas-a-Pagar": "https://youtu.be/dG6J8fB9tLU",
    "Contas-Recorrentes": "https://youtu.be/D3QO9jeR-RM",
    "Movimentos-Financeiros": "https://youtu.be/1PPoTubG8Pg",
    "Checkin": "https://youtu.be/JKpDjyG66AQ",
    "Prontuario-Uso": "https://youtu.be/ROWzOJCBtS8",
    "Contrato": "https://youtu.be/W0tM-M-Ga7I",
    "Contrato-D4Sign": "https://youtu.be/Yhm5e62-AAE",
    "Cobranca-de-Paciente": "https://youtu.be/-uPZTlWCyIE",
    "Pagamento-de-Profissionais": "https://youtu.be/H0T2N9hpmhQ",
    "Dashboard-de-Agenda": "https://youtu.be/HBkuZgUVC98",
    "Prontuario-Auditoria": "https://youtu.be/gwvqZfQ7m00",
    "Dashboard-Financeiro-e-Fluxo-Caixa": "https://youtu.be/vupICAiGvz0",
    "Conciliacao-Bancaria-OFX": "https://youtu.be/LbYMfINIHig",
    "WhatsApp": "https://youtu.be/EKtW7eF_zbI",
    "Area-do-Profissional": "https://youtu.be/LLv1_GoHpWk",
    "Previsao-de-Faturamento": "https://youtu.be/b7987xZIiW4",
    "Totem-de-Checkin": "https://youtu.be/V9basjnven4",
    "Painel-de-Chegada": "https://youtu.be/Z1p-_nAiEXQ",
    "Responsaveis-do-Paciente": "https://youtu.be/nuGjP7RZ7vY",
    "Revisao-Cadastral": "https://youtu.be/tvz80x3cVoc",
    "Estorno-de-Baixas": "https://youtu.be/uBzYuxTsBOM",
    "Liquidacao-Financeira-Cheque-e-Cartao": "https://youtu.be/dy2barqlSVg",
}


# Texto de apresentação de cada página (aparece logo abaixo do título). Chave = pasta de origem.
# Explica o que é a rotina, para que serve e quando usar; substitui o subtítulo curto do manual.
INTRO_SITE = {
    "Manual-Base-ClinSis": "Ponto de partida para quem vai usar o ClinSis. Apresenta o sistema, o fluxo geral de trabalho e os cadastros essenciais (clínica, setores, especialidades, profissionais, pacientes e operadoras), além do cadastro de usuários e da criação da agenda. Leia primeiro: as demais rotinas dependem do que é configurado aqui.",
    "Cadastro-de-Especialidades": "As especialidades definem a área de atuação de cada profissional e influenciam outras rotinas: o Tipo de Cobrança determina como o profissional é pago (por sessão ou por paciente) e o Relatório Compartilhado controla quais prontuários podem ser vistos entre profissionais. Cadastre-as antes dos profissionais, das tabelas de valores e da agenda.",
    "Cadastro-de-Servicos": "Serviço é o item que a clínica vende ao paciente dentro de um Contrato (por exemplo, um pacote de sessões). Este manual mostra como cadastrar os serviços, reajustar preços em massa e onde cada serviço aparece no sistema. Cadastre os serviços antes de criar contratos.",
    "Checkin": "O Check-in registra a chegada do paciente à clínica. Quando o atendimento é cobrável, o pagamento já pode ser lançado na hora, evitando cobranças esquecidas e mantendo o caixa conferido no mesmo dia. Rotina diária da recepção.",
    "WhatsApp": "Envia lembretes e pedidos de confirmação aos pacientes pelo WhatsApp, reduzindo faltas e horários vagos. Existem dois modos: envio manual, feito pela recepção, e envio automático pela API oficial da Meta. O manual cobre requisitos, configuração, templates, consentimento e acompanhamento dos envios.",
    "Dashboard-de-Agenda": "O Dashboard é um painel que reúne, numa única tela e em forma de cards, gráficos e tabelas, os principais números de um período, para que o gestor acompanhe o desempenho sem montar relatórios manualmente. O Dashboard de Agenda mostra sessões realizadas, presença e faltas (absenteísmo), antecedência dos agendamentos, ocupação da agenda e faturamento por convênio. Serve para avaliar a produtividade da clínica, identificar problemas como excesso de faltas e apoiar decisões. O manual explica o que cada indicador significa e como conferir o número dentro do sistema.",
    "Layout-de-Contrato": "O layout é o modelo (template) usado para gerar o PDF de todos os contratos da clínica: texto, cabeçalho e dados que aparecem no documento. Aqui você aprende a editar o modelo, usar o modelo padrão, pré-visualizar e ativar o layout. Configure antes de emitir os primeiros contratos.",
    "Contrato": "Contrato formaliza a venda de serviços ao paciente, com as condições de pagamento acordadas. Este manual acompanha o ciclo completo sem assinatura digital: criação, adição de serviços, fechamento (que gera a Conta a Receber), aviso de vencimento e renovação.",
    "Contrato-D4Sign": "Complementa o Contrato com assinatura eletrônica pela D4Sign: o contrato é enviado ao paciente para assinar à distância, a assinatura é acompanhada no sistema e, quando concluída, o contrato é fechado automaticamente. Evita impressão e coleta de assinatura em papel.",
    "Prontuario-Configuracao": "Prepara o prontuário eletrônico antes do uso pelos profissionais: Tipos de prontuário (a estrutura de cada modelo), Alíneas (os campos de cada tipo) e Textos padrão (frases prontas para agilizar o preenchimento). Rotina feita pela administração, normalmente uma vez e depois ajustada conforme a necessidade.",
    "Prontuario-Uso": "Passo a passo do profissional no prontuário: encontrar, criar, preencher, finalizar, consultar e imprimir prontuários, além de tags e consulta a prontuários de outros profissionais. Mostra também o que não pode ser alterado depois de finalizado.",
    "Prontuario-Auditoria": "Relatórios para a administração conferir se cada atendimento realizado gerou o prontuário correspondente: Auditoria de Prontuários, Produção de Prontuários e Atendimentos Sequenciais. Ajuda a identificar atendimentos sem registro e inclui um roteiro de conferência mensal.",
    "Area-do-Profissional": "Visão do profissional de saúde no ClinSis: home com resumo do dia e pendências, agenda, lista de pacientes, prontuário e atendimento (receituário). Reúne em um só lugar o que o profissional precisa no dia a dia, inclusive pelo celular.",
    "Tabela-de-Precos-Cobranca": "Define quanto a clínica cobra por sessão, por Especialidade, Profissional e Operadora. É a base do cálculo da Cobrança de Paciente e da Previsão de Faturamento. O manual mostra o cadastro, o reajuste de preço em massa e a diferença para a Tabela de Pagamento.",
    "Tabela-de-Precos-Pagamento": "Define quanto a clínica paga a cada profissional, por Especialidade e Profissional, incluindo valores por tipo de marcação. É a base do cálculo do Pagamento de Profissionais. O manual mostra o conceito de Tabela de Valores, as abas de valores e o reajuste de preço em massa.",
    "Previsao-de-Faturamento": "Estima quanto a clínica deve faturar no mês com base na agenda, nos valores cadastrados e na probabilidade histórica de comparecimento. Serve para planejar o caixa, acompanhar a meta e conferir agenda e financeiro. O manual explica a configuração, como o valor é calculado e como conferir cada número.",
    "Cobranca-de-Paciente": "Calcula e gera, de uma só vez, a cobrança dos pacientes particulares do mês, criando as Contas a Receber correspondentes. Cada especialidade cobra de uma de duas formas: por sessão, pelo valor da Tabela de Valores para Cobrança, ou por paciente, pelo valor do plano escolhido, uma única vez no mês. Possui relatórios sintético e analítico para conferência e proteção contra cobrança em duplicidade.",
    "Pagamento-de-Profissionais": "Calcula e gera, de uma só vez, o repasse de todos os profissionais no mês a partir das sessões realizadas, criando as Contas a Pagar correspondentes. Possui relatórios sintético e analítico, exportação para planilha e depende da Tabela de Valores para Pagamento.",
    "Cadastro-Plano-de-Contas": "O Plano de Contas organiza as categorias de receitas e despesas da clínica (por exemplo, aluguel, salários, consultas). Cada lançamento financeiro é classificado nele, o que permite saber de onde vem e para onde vai o dinheiro. Cadastre-o antes de lançar contas a pagar e a receber.",
    "Cadastro-Centro-de-Custo": "O Centro de Custo divide a clínica em setores ou áreas (por exemplo, recepção, fisioterapia) para mostrar qual parte gera receita e qual gera despesa. Complementa o Plano de Contas, que diz o tipo do gasto, enquanto o Centro de Custo diz onde ele ocorreu.",
    "Conta-Financeira": "Conta Financeira é o local onde o dinheiro da clínica fica: conta bancária, caixa ou carteira. Todo recebimento e pagamento é lançado em uma delas. O manual explica o cadastro, onde ela é usada e a validação entre Conta Financeira e Forma de Pagamento.",
    "Contas-Recorrentes": "Cadastro de contas que se repetem todo mês, ou em outro período (aluguel, internet, mensalidades), geradas automaticamente como Contas a Pagar ou a Receber. Evita lançar a mesma conta a cada mês e reduz esquecimentos.",
    "Contas-a-Pagar": "Controle das despesas da clínica: cadastro das contas, acompanhamento de vencimentos por indicadores e baixa (pagamento) quando elas são quitadas. Os pagamentos baixados alimentam os Movimentos Financeiros e o fluxo de caixa.",
    "Contas-a-Receber": "Controle dos valores que pacientes e convênios devem à clínica: cadastro das parcelas, acompanhamento de vencimentos e baixa (recebimento). Os recebimentos baixados alimentam os Movimentos Financeiros e o fluxo de caixa.",
    "Movimentos-Financeiros": "Extrato de cada Conta Financeira: lista todas as entradas e saídas já realizadas, vindas de baixas de contas, caixa e transferências. Serve para conferir o saldo, conciliar com o banco e fazer transferências entre contas.",
    "Modulo-de-Caixa": "Controle diário do caixa da clínica: abertura, lançamentos manuais (suprimento e sangria), recebimentos e pagamentos automáticos, fechamento e histórico. Garante que o dinheiro em caixa confira ao fim de cada dia ou turno.",
    "Totem-de-Checkin": "Tela da portaria onde o paciente, ou o responsável, registra a chegada sozinho informando CPF e data de nascimento. A recepção vê o selo de chegada na agenda. Explica como ativar, autorizar o equipamento e o que o paciente vê.",
    "Painel-de-Chegada": "Mostra numa TV da clínica o profissional e o paciente que acabou de chegar, com aviso sonoro, e avisa o profissional no sistema. Explica a configuração, a autorização da TV e como avisar a chegada pelo Check-in ou pela Agenda.",
    "Responsaveis-do-Paciente": "Cada paciente pode ter quantos responsáveis forem necessários, com parentesco e situação. Explica como cadastrar, a opção de exigir responsável para menores de 18 anos e o uso do responsável no totem.",
    "Revisao-Cadastral": "Mantém endereço e contato dos pacientes atualizados: lista de pendentes, aviso na agenda, no check-in e no cadastro, e o prazo de revisão como parâmetro da clínica.",
    "Efetividade-WhatsApp": "Mostra se o lembrete por WhatsApp vale a pena: taxa de falta de quem recebeu e de quem não recebeu o aviso, respostas, faltas evitadas e custo por falta evitada.",
    "Recebimento-na-Agenda": "Nos atendimentos particulares, o pagamento do paciente ou do responsável pode ser recebido direto na linha da agenda. O sistema gera a Conta a Receber já com a baixa, emite o recibo e marca na agenda o que foi pago. Rotina diária da recepção.",
    "Estorno-de-Baixas": "Como desfazer uma baixa de Contas a Receber ou a Pagar, com motivo e histórico, e como conferir o efeito no dashboard financeiro, nos relatórios e nos movimentos financeiros.",
    "Liquidacao-Financeira-Cheque-e-Cartao": "Controle de cheques (recebidos e emitidos) e de cartão: o título é quitado na baixa, mas o dinheiro só entra na conta quando o cheque é compensado ou a parcela do cartão é repassada. Um cheque pode pagar vários títulos; a devolução gera estorno e nova cobrança.",
    "Conciliacao-Bancaria-OFX": "Confere o extrato do banco com os Movimentos Financeiros do ClinSis a partir de um arquivo OFX exportado do banco. O sistema sugere os pares e aponta divergências, garantindo que o saldo do sistema reflita o saldo real da conta.",
    "Dashboard-Financeiro-e-Fluxo-Caixa": "O Dashboard é um painel que reúne, numa única tela, os principais números de um período em indicadores, tabelas e gráficos, para que o gestor entenda a situação sem montar relatórios manualmente. O Dashboard Financeiro resume o que entrou, o que saiu, o resultado e o saldo de cada conta, com rankings e comparativo mensal. O Fluxo de Caixa mostra a movimentação por dia, semana ou mês e projeta o saldo futuro com base nas contas a pagar e a receber em aberto. Servem para acompanhar a saúde financeira, antecipar faltas de caixa e apoiar decisões. O manual explica cada indicador e de onde ele vem no sistema.",
}

GUIA_CONSULTORIO = """# Guia do Consultório

Para consultórios e clínicas que só fazem consulta, com um ou mais profissionais. A agenda é mais simples: não tem as colunas de sessões. Convênio não faz parte deste guia.

## Antes de começar: quem agenda e quem recebe

- Quem agenda e recebe é a recepção ou quem atende (perfil Atendente ou Administrador).
- O perfil Profissional, sozinho, não abre a tela de agendamento.
- Se o médico mesmo agenda: no cadastro de acessos, dê a ele um segundo perfil, Atendente. Para receber pela agenda, ligue também a permissão "Permite receber atendimento particular pela agenda".
- Se o médico só quer receber: não precisa trocar de perfil. Com a permissão acima e o módulo Receituário ligado, ele recebe no menu Pacientes do dia, no botão Receber.
- Depois de mudar perfis ou permissões, quem está logado precisa sair e entrar de novo.

## Passo 1 — Preparar a agenda do mês

Há dois jeitos de abrir o mês:

- **Mais rápido:** quando falta o mês atual ou o próximo, a tela Agenda mostra um aviso com o botão **Criar agenda**. Ele já grava os horários de todos os profissionais, repetindo os dias da semana do mês anterior.
- **Conferindo antes:** clique em **Novo**, escolha o mês e salve. A tela de horários abre com uma sugestão, feita a partir da agenda anterior. Nada é salvo até você clicar em **Revisar antes de gravar** e depois em **Confirmar e gravar**. Com mais de um profissional, repita para cada um.

Na sugestão:

- Cada dia da semana recebe os horários que tinha na agenda anterior. Os pacientes não são copiados.
- Os feriados e as ausências do profissional ficam de fora.
- Clique em um horário tracejado para tirá-lo. Ele fica riscado; clique de novo para voltar.
- No calendário, os feriados aparecem com outra cor. Passe o mouse no dia para ver o nome.

[Ver o passo a passo e o vídeo](1-preparar-a-agenda.md){ .md-button }

## Passo 2 — Agendar a consulta e marcar a presença

Escolha o profissional, o dia e o horário, o paciente e o serviço (consulta). No dia, marque a presença do paciente.

Para marcar outro paciente no mesmo horário, use **Encaixar outro paciente**, nas Opções da linha. O sistema avisa que o horário já está ocupado e pede a sua confirmação.

[Ver o passo a passo e o vídeo](2-agendar-e-marcar-presenca.md){ .md-button }

## Passo 3 — Receber o pagamento

- Pela recepção: na linha do atendimento na agenda, use Receber, escolha a forma de pagamento e emita o recibo. A opção só aparece em atendimento particular.
- Pelo médico: em Pacientes do dia (lista só os pacientes dele no dia), botão Receber. Depois de pago aparece o selo Pago.

[Ver o passo a passo e o vídeo](3-receber-o-pagamento.md){ .md-button }

## Quando um profissional vai se ausentar

Para férias, congresso ou licença, cadastre a ausência em Configurações → **Ausência do profissional**.

- Clique em Novo, escolha o profissional, informe as datas de início e fim e, se quiser, o motivo.
- Ao salvar, o sistema mostra os pacientes que já estavam marcados nesse período. Eles continuam marcados: remarque ou avise cada um.
- Nesses dias o sistema não deixa marcar paciente nem criar horários para esse profissional.
- Na agenda, o dia mostra o aviso "Ausente neste dia" com o nome do profissional.
- Para cancelar a ausência, use a lixeira na mesma tela.

## Fila de espera

Para anotar quem quer uma vaga e ainda não tem horário, use Configurações → **Fila de espera**.

- Clique em Novo e informe o nome, o celular, o profissional (ou "qualquer profissional"), a prioridade e uma observação.
- A lista mostra primeiro quem tem prioridade alta e, depois, quem espera há mais tempo.
- Quando abrir uma vaga, use o botão do WhatsApp: ele abre a conversa com a mensagem pronta. O envio é sempre feito por você.
- Se a pessoa for marcada, use "Agendado" para tirá-la da fila. Para apagar, use a lixeira.
- Na agenda, uma faixa mostra quantas pessoas aguardam e com qual profissional, com o link "Abrir a fila".

## Observações

- Convênio fica fora deste guia.
- Quem não é administrador precisa da permissão de receber pela agenda.
"""


def slugify(nome):
    s = nome.lower()
    s = (s.replace("ç", "c").replace("ã", "a").replace("á", "a").replace("â", "a")
           .replace("é", "e").replace("ê", "e").replace("í", "i").replace("ó", "o")
           .replace("ô", "o").replace("õ", "o").replace("ú", "u"))
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def limpar_para_usuario_final(md):
    """Remove do texto do manual o que é técnico (arquivos de código, banco de dados, notas de
    correção interna), já que o site é destinado ao usuário final."""
    saida = []
    pular_nivel = None
    tabela_tecnica = False
    for l in md.split("\n"):
        m = re.match(r"^(#+)\s+(.*)", l)
        if m:
            nivel = len(m.group(1))
            if pular_nivel is not None and nivel <= pular_nivel:
                pular_nivel = None
            if pular_nivel is None and re.search(r"anexo t[eé]cnico", m.group(2), re.I):
                pular_nivel = nivel
                continue
        if pular_nivel is not None:
            continue
        if re.match(r"^>\s*.{0,4}Corre[cç][aã]o (feita|realizada)", l):
            continue
        if re.match(r"^(Assista ao v[ií]deo narrado|V[ií]deo narrado desta rotina)", l):
            continue  # o site já traz o vídeo incorporado na seção "Vídeo narrado"
        if l.startswith("|"):
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cel) == 3 and cel[1].startswith("Origem no banco"):
                tabela_tecnica = True
                l = "| Campo / Label na tela | O que é / de onde vem |"
            elif tabela_tecnica and len(cel) >= 3:
                if set(l.strip()) <= set("|- :"):
                    l = "|---|---|"
                else:
                    extra = " *(obrigatório)*" if cel[2].lower().startswith("obrigat") else ""
                    l = f"| {cel[0]} | {cel[1]}{extra} |"
        else:
            tabela_tecnica = False
        saida.append(l)
    return "\n".join(saida).replace("preservado no banco", "preservado no sistema")


def extrair_intro(md_path):
    if not os.path.exists(md_path):
        return None, None
    with open(md_path, encoding="utf-8") as f:
        linhas = f.readlines()
    titulo = None
    intro = []
    i = 0
    while i < len(linhas):
        l = linhas[i].strip()
        if l.startswith("# ") and titulo is None:
            titulo = l[2:].strip()
            i += 1
            continue
        if titulo is not None:
            if l.startswith("#"):
                break
            if l.startswith(">") or l.startswith("!["):
                i += 1
                continue
            if l:
                intro.append(l)
                if len(" ".join(intro)) > 500:
                    break
            elif intro:
                break
        i += 1
    return titulo, " ".join(intro) if intro else None


def main():
    if os.path.exists(DOCS):
        shutil.rmtree(DOCS)
    os.makedirs(DOCS)
    assets_dir = os.path.join(DOCS, "assets")
    os.makedirs(assets_dir)

    categorias = {}  # slug -> (nome, [ (slug_pagina, titulo_menu) ])

    for pasta, categoria, cat_slug, titulo_menu in ROTINAS:
        origem = os.path.join(ENTREGA, pasta)
        if not os.path.isdir(origem):
            print("AVISO: pasta não encontrada:", origem)
            continue

        arquivos = os.listdir(origem)
        pdfs = sorted([a for a in arquivos if a.lower().endswith(".pdf")])
        pdf_completo = next((a for a in pdfs if "simplificado" not in a.lower()), None)
        pdf_simples = next((a for a in pdfs if "simplificado" in a.lower()), None)
        mds = [a for a in arquivos if a.lower().endswith(".md")]
        md_path = os.path.join(origem, mds[0]) if mds else None

        titulo, intro = extrair_intro(md_path) if md_path else (None, None)
        titulo = titulo or titulo_menu
        intro = INTRO_SITE.get(pasta, intro)

        # copia PDFs para docs/assets/<pasta>/
        dest_assets = os.path.join(assets_dir, pasta)
        os.makedirs(dest_assets, exist_ok=True)
        for pdf in pdfs:
            if pdf == pdf_completo and pdf_simples:
                continue  # o completo tem coluna técnica (banco/código): não é publicado para o usuário final
            shutil.copy2(os.path.join(origem, pdf), os.path.join(dest_assets, pdf))

        pagina_slug = slugify(pasta.split("/")[-1])
        if cat_slug == "consultorio" and cat_slug not in categorias:
            os.makedirs(os.path.join(DOCS, cat_slug), exist_ok=True)
            with open(os.path.join(DOCS, cat_slug, "index.md"), "w", encoding="utf-8") as f:
                f.write(GUIA_CONSULTORIO)
            categorias[cat_slug] = [categoria, [(f"{cat_slug}/index.md", "Guia do Consultório")]]
        pagina_dir = os.path.join(DOCS, cat_slug)
        os.makedirs(pagina_dir, exist_ok=True)
        pagina_path = os.path.join(pagina_dir, pagina_slug + ".md")

        linhas_md = [f"# {titulo}", ""]
        if intro:
            linhas_md += [intro, ""]

        linhas_md += ["## Documentação em PDF", ""]
        pdf_publico = pdf_simples or pdf_completo
        if pdf_publico:
            linhas_md.append(f"- [📄 Manual em PDF](../assets/{pasta}/{pdf_publico})")
        linhas_md.append("")

        linhas_md += ["## Vídeo narrado", ""]
        yt = YOUTUBE_LINKS.get(pasta)
        if yt:
            if isinstance(yt, str):
                vid = yt.rstrip("/").split("/")[-1]
                linhas_md.append(
                    '<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;">'
                    f'<iframe src="https://www.youtube.com/embed/{vid}?rel=0" title="Vídeo narrado" '
                    'style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" '
                    'allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture" '
                    'allowfullscreen></iframe></div>')
                linhas_md.append("")
                linhas_md.append(f"[Abrir no YouTube]({yt})")
            else:
                linhas_md.append(f"- [▶️ Assistir com legenda]({yt[0]})")
                linhas_md.append(f"- [▶️ Assistir sem legenda]({yt[1]})")
        else:
            linhas_md.append("*Vídeo em processo de publicação — o link será adicionado aqui assim que estiver disponível no YouTube.*")
        linhas_md.append("")

        if md_path:
            linhas_md += ["## Conteúdo completo do manual", "", "---", ""]
            with open(md_path, encoding="utf-8") as f:
                conteudo = f.read()
            # remove o H1 duplicado do topo do md original
            conteudo = re.sub(r"^#\s+.*\n", "", conteudo, count=1)
            # remove blocos de imagem (![legenda](arquivo.png) + linha em branco + _legenda_),
            # pois os screenshots originais não fazem parte da entrega final (só o PDF já renderizado os tem)
            conteudo = re.sub(r"!\[.*?\]\([^)\n]+\.png\)\n\n_.*?_\n", "", conteudo, flags=re.DOTALL)
            linhas_md.append(limpar_para_usuario_final(conteudo))

        with open(pagina_path, "w", encoding="utf-8") as f:
            f.write("\n".join(linhas_md))

        categorias.setdefault(cat_slug, [categoria, []])
        categorias[cat_slug][1].append((f"{cat_slug}/{pagina_slug}.md", titulo_menu))

    # index.md
    with open(os.path.join(DOCS, "index.md"), "w", encoding="utf-8") as f:
        f.write("# Documentação de Rotinas do ClinSis\n\n")
        f.write("Central de manuais (PDF) e vídeos narrados de cada rotina do sistema, organizados por área.\n\n")
        f.write("**Qual é o seu caso?**\n\n")
        f.write("[Consultório](consultorio/index.md){ .md-button .md-button--primary } ")
        f.write("[Clínica com especialidades](agenda/checkin.md){ .md-button }\n\n")
        for cat_slug, (nome, paginas) in categorias.items():
            f.write(f"## {nome}\n\n")
            for caminho, titulo_menu in paginas:
                f.write(f"- [{titulo_menu}]({caminho})\n")
            f.write("\n")

    # mkdocs.yml
    nav_lines = ["nav:", "  - Início: index.md"]
    for cat_slug, (nome, paginas) in categorias.items():
        nav_lines.append(f"  - {nome}:")
        for caminho, titulo_menu in paginas:
            nav_lines.append(f"      - {titulo_menu}: {caminho}")

    mkdocs_yml = f"""site_name: Documentação ClinSis
site_description: Manuais e vídeos das rotinas do sistema ClinSis
theme:
  name: material
  language: pt-BR
  palette:
    - scheme: default
      primary: indigo
      toggle:
        icon: material/brightness-7
        name: Modo escuro
    - scheme: slate
      primary: indigo
      toggle:
        icon: material/brightness-4
        name: Modo claro
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.top
    - search.suggest
    - content.action.edit
markdown_extensions:
  - admonition
  - attr_list
  - tables
  - toc:
      permalink: true
site_dir: publicado
{chr(10).join(nav_lines)}
"""
    with open(os.path.join(SITE, "mkdocs.yml"), "w", encoding="utf-8") as f:
        f.write(mkdocs_yml)

    print("Site gerado em", SITE)
    print("Rotinas processadas:", sum(len(v[1]) for v in categorias.values()))


if __name__ == "__main__":
    main()
