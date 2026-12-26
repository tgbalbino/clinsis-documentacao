# Dashboard de Agenda

_O que significa cada informação e como conferir cada uma no sistema_

Versão 4.0 — 26/12/2026

O Dashboard de Agenda reúne, num só lugar, números sobre os atendimentos de um período: sessões, pacientes, presença/falta, ocupação da agenda e faturamento por convênio. Este manual explica o que cada card, gráfico e tabela representa, como o número é calculado e, principalmente, como conferir cada valor dentro do sistema — com um exemplo real passo a passo (Setembro/2026).

Assista ao vídeo narrado desta rotina: [https://youtu.be/YqlpWYxrUGE](https://youtu.be/YqlpWYxrUGE)

---

## Onde encontrar e os filtros: competência e método

Acesso em Agenda → Dashboard Agenda (perfil administrador). O Dashboard trabalha por competência mensal: escolha o Mês e o Ano e, se quiser, o Método (todos os métodos ou um específico, como JEDI ou Padrão), e clique em Buscar. O mês inteiro é sempre considerado, o que evita números de um intervalo incompleto. O botão de borracha volta ao mês corrente. O filtro de Profissional existe no sistema, mas não aparece na tela: o Dashboard mostra todos os profissionais juntos.

| Botão ou opção | Para que serve |
|---|---|
| Buscar | Calcula o Dashboard para a competência e o método escolhidos. |
| Ver sessões | Abre a lista das sessões registradas da competência (com Inclusão e Antecedência), com o botão Exportar. |
| Relatório | Abre o relatório de Agenda da competência, já com o método escolhido. Só fica disponível para um mês completo com uma única agenda. |
| Borracha | Volta ao mês corrente e a todos os métodos. |
| Exibir indicadores resumidos | Liga ou desliga os cartões do topo (entradas, saídas e taxas). A escolha fica guardada para o usuário. |

![Dashboard filtrado para a competência Setembro/2026: filtros, entradas e saídas de pacientes e cards de sessões e taxas.](N01-topo.png)

_Dashboard filtrado para a competência Setembro/2026: filtros, entradas e saídas de pacientes e cards de sessões e taxas._

> ⚠️ Os números dos prints desta versão vêm do banco de demonstração em dezembro/2026 (competência Setembro/2026, em que o fechamento do mês marcou muitas sessões em branco como Ausente). Os exemplos passo a passo mais abaixo foram conferidos em 30/09/2026 e podem trazer números diferentes dos prints novos; o raciocínio de conferência é o mesmo.

## Entradas e saídas de pacientes

No alto, dois cartões comparam o mês com o anterior: Entradas de pacientes (registros de entrada de pacientes, pela data da entrada no mês) e Saídas de pacientes (registros de saída, pela data da saída), com a variação em relação ao mês anterior. Clique no cartão para ver a evolução dos últimos 6 meses, com gráfico e tabela (registros, pacientes e variação).

![Evolução das entradas de pacientes nos últimos 6 meses: gráfico e tabela com a variação mês a mês.](N13-entradas-pacientes.png)

_Evolução das entradas de pacientes nos últimos 6 meses: gráfico e tabela com a variação mês a mês._

## Atenção: o que o Dashboard conta como "sessão"

> ⚠️ O Dashboard só enxerga sessões que já têm uma data registrada. O sistema só grava essa data quando a sessão é marcada como PRESENTE, AUSENTE, AUSENTE - JUSTIFICATIVA ou REMARCAÇÃO. Por isso: (1) sessões ainda em branco (sem marcação) não aparecem nas taxas e nos cards do topo (elas são mostradas à parte, em "Sessões passadas sem marcação" e no quadro "Sessões passadas do mês"); (2) PAC. DESMARCOU e PRO. DESMARCOU não aparecem (por isso o gráfico não tem fatias de desmarcação). Em outras palavras, o Dashboard mostra sessões registradas, e não todas as sessões agendadas — a própria tela traz esse aviso e os cards foram renomeados para deixar isso claro.

Exemplo real (Agenda de Setembro/2026): a agenda tem 76 sessões previstas — 69 ainda pendentes, 3 marcadas como Presente e 4 como Ausente. O Dashboard mostra 7 (3 + 4). Os relatórios de Agenda (que contam as sessões previstas) mostram 76.

## Exemplo passo a passo: conferindo Sessões Registradas, Presença e Absenteísmo

Estes números do Dashboard de Setembro: Sessões Registradas = 7, Taxa de Presença = 42,9%, Taxa de Absenteísmo = 57,1%. Para conferir dentro da Agenda:

| Passo | O que fazer |
|---|---|
| 1 | Menu Agenda → na linha do mês (2026 / SETEMBRO) clique em Acessar. |
| 2 | Clique em Filtros. No campo Sessão 1, escolha PRESENTE e clique em Filtrar. Veja no rodapé: "Total de registros: 2". |
| 3 | Repita trocando para Sessão 2 (resultado: 0), Sessão 3 (0), Sessão 4 (1) e Sessão 5 (0). Some: 2 + 0 + 0 + 1 + 0 = 3 presentes. |
| 4 | Repita tudo com AUSENTE: Sessão 1 = 1, Sessão 2 = 2, Sessão 3 = 1, Sessão 4 = 0 e Sessão 5 = 0. Soma = 4 ausentes. |
| 5 | Sessões Registradas = 3 + 4 = 7. Taxa de Presença = 3 ÷ 7 = 42,9%. Taxa de Absenteísmo = 4 ÷ 7 = 57,1%. Bate com o Dashboard. |

![Tela Agenda de Setembro/2026 (botão Acessar): sem filtros mostra 27 linhas de agendamento (cada linha pode ter até 5 sessões).](22-agendamento-grade-mes.png)

_Tela Agenda de Setembro/2026 (botão Acessar): sem filtros mostra 27 linhas de agendamento (cada linha pode ter até 5 sessões)._

![Filtros → Sessão 1 = PRESENTE.](23a-modal-filtro-sessao1-presente.png)

_Filtros → Sessão 1 = PRESENTE._

![Resultado: "Total de registros: 2" — as linhas cuja Sessão 1 é PRESENTE.](23-agendamento-filtro-sessao1-presente.png)

_Resultado: "Total de registros: 2" — as linhas cuja Sessão 1 é PRESENTE._

> ⚠️ Por que somar as 5 colunas? A grade tem uma linha por agendamento, com até 5 sessões (Sessão 1 a 5). O Dashboard conta cada sessão, então é preciso somar o resultado de cada coluna. Se o período passar de um mês, repita para cada mês (a Agenda é mensal) e some — o Dashboard usa a data da sessão, não o mês da agenda.

## Taxa de Absenteísmo: o que é e como conferir

Absenteísmo é o nome técnico das faltas: de cada 100 sessões em que o paciente deveria comparecer, quantas ele faltou. No ClinSis a conta é Ausentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100, a mesma base da Taxa de Presença (Presença + Absenteísmo + Justificadas somam 100%). Só entram na conta as sessões já marcadas como PRESENTE, AUSENTE ou AUSENTE - JUSTIFICATIVA; a justificada conta na base mas não no percentual de faltas. Remarcações, desmarcações e sessões em branco ficam fora da fórmula. Atenção: por isso as duas taxas valem só para as sessões marcadas (os cards trazem a dica "das marcadas"); veja a seção "Quanto já foi marcado" mais abaixo.

Exemplo de Setembro/2026: 3 presentes e 4 ausentes. Absenteísmo = 4 ÷ (3 + 4) × 100 = 57,1% (e a Presença é 3 ÷ 7 = 42,9%). O card é vermelho e, ao clicar nele, abre a lista das sessões que faltaram.

| Onde conferir | Como |
|---|---|
| No próprio Dashboard | Clique no card Taxa de Absenteísmo: abre a lista Ausentes (4), com data, sessão, paciente, profissional, especialidade, operadora, status, inclusão e antecedência. O total da lista é o numerador da taxa. |
| Agenda (grade do mês) | Agenda → Acessar → Filtros → Sessão 1 a 5 = AUSENTE e depois PRESENTE, somando as cinco colunas (passo a passo acima). |
| Relatório Agenda - Qtd Marcação | Relatórios → Agenda - Qtd Marcação (escolha a agenda do mês): a linha TOTAL traz Presentes e Ausentes do mês (Setembro: 3 e 4). Divida Ausentes ÷ (Presentes + Ausentes + Ausências justificadas). |
| Relatório da Agenda | Na lista de agendas, Mais ações → Relatório: resumo do mês com presentes, ausentes e desmarcações. |

![Ao clicar em Taxa de Absenteísmo (Setembro/2026): as 4 sessões ausentes, com a data de inclusão do agendamento e a antecedência em dias.](49-drilldown-ausentes.png)

_Ao clicar em Taxa de Absenteísmo (Setembro/2026): as 4 sessões ausentes, com a data de inclusão do agendamento e a antecedência em dias._

![Relatórios → Agenda - Qtd Marcação (Agenda 2026/SETEMBRO): a linha TOTAL mostra 76 sessões previstas, 3 presentes, 4 ausentes e 69 pendentes (coluna Outras).](24-relatorio-qtd-marcacao.png)

_Relatórios → Agenda - Qtd Marcação (Agenda 2026/SETEMBRO): a linha TOTAL mostra 76 sessões previstas, 3 presentes, 4 ausentes e 69 pendentes (coluna Outras)._

> ⚠️ Sobre o relatório "Agenda - Qtd Marcação": a linha TOTAL soma o mês inteiro, em todas as páginas (Setembro: 76 sessões, 3 presentes, 4 ausentes, 0 ausência justificada), e a coluna Ausência Justificada é separada de Ausente, como no Dashboard. Atenção: "Qtde. Sessões" continua sendo o número de sessões previstas (76), não as registradas (7); a coluna "Outras" (69) são as sessões ainda pendentes.

## Dias de Antecedência: o que é e como conferir

Antecedência é quanto tempo o agendamento ficou na agenda antes da sessão: são os dias entre a data em que o agendamento foi incluído no sistema e a data da sessão. Exemplo: um paciente incluído na agenda em 19/07/2026 e atendido em 20/09/2026 tem 63 dias de antecedência. O card Dias de Antecedência (média) é a média desse número em todas as sessões registradas do período, e ajuda a saber com quanta folga os pacientes costumam ser agendados. Na coluna Antecedência (dias) das listas, a conta de cada linha é Data da sessão − Inclusão.

Um detalhe importante: a data de inclusão é a do agendamento (a linha da Agenda, que pode ter até 5 sessões), não a de cada sessão. Por isso as sessões do mesmo agendamento partilham a mesma inclusão, e as sessões mais distantes da inclusão (por exemplo, a Sessão 5 de um pacote semanal) têm antecedência maior que a Sessão 1. Uma sessão de agendamento incluído no mesmo dia tem antecedência 0, e agendamentos antigos, como o de 293 dias do exemplo, puxam a média para cima.

Como conferir: a data de inclusão do agendamento não aparece em outra tela da Agenda, por isso a conferência é feita nas listas do próprio Dashboard: (1) clique em um card de sessões (por exemplo, Taxa de Absenteísmo ou Taxa de Presença) ou em Ver sessões para abrir as sessões do período; (2) confira em cada linha que Antecedência = Data − Inclusão; (3) some a coluna Antecedência e divida pelo número de linhas. Setembro/2026: 293 + 244 + 166 + 63 + 63 + 63 + 0 = 892; 892 ÷ 7 = 127,4, igual ao card. O botão Exportar CSV leva a mesma lista (com a coluna Dias de antecedência) para o Excel.

![Ver sessões (Setembro/2026): as 7 sessões registradas, com Inclusão e Antecedência (dias). A média da coluna é o card "Dias de Antecedência (média)".](50-ver-sessoes-todas.png)

_Ver sessões (Setembro/2026): as 7 sessões registradas, com Inclusão e Antecedência (dias). A média da coluna é o card "Dias de Antecedência (média)"._

## Os cards do topo — o que são e como conferir

| Card | O que é / como é calculado | Como conferir no sistema |
|---|---|---|
| Sessões Registradas (antes "Total de Sessões") | Quantidade de sessões registradas (com data) no período: Presente, Ausente, Ausente-Justificativa e Remarcação. | Agenda → Acessar → Filtros → somar as colunas Sessão 1 a 5 por status (exemplo acima). |
| Sessões Passadas do Mês (com e sem marcação) | Total das sessões do mês da agenda que já aconteceram: as marcadas (Presente, Ausente, Ausência justificada) mais as que ficaram em branco. É a base dos quatro cards de distribuição ("Presença, ausência e sem marcação"). Sessões futuras, desmarcações e remarcações ficam de fora. | Soma dos quatro cards de distribuição (veja a seção "Quanto já foi marcado"). |
| Pacientes com Sessão Registrada (antes "Pacientes Atendidos") | Pacientes distintos com ao menos uma sessão registrada no período (inclui quem faltou). | Na Agenda filtrada (Sessão = PRESENTE/AUSENTE), contar os nomes diferentes da coluna Paciente. |
| Taxa de Presença (das marcadas) | Presentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100. Só sessões marcadas; sessões em branco não contam como presença nem como ausência. Passe o mouse no card para ver a dica. | Contagens de PRESENTE, AUSENTE e AUSENTE - JUSTIFICATIVA na Agenda (exemplo acima). |
| Taxa de Absenteísmo (só faltas, das marcadas) | Ausentes ÷ (Presentes + Ausentes + Ausências justificadas) × 100. Justificadas entram na base, mas não no percentual de faltas. | Idem — ver seção anterior. |
| Pacientes Novos | Pacientes cuja primeira sessão registrada de toda a história cai dentro do período. | Relatórios → Histórico do Paciente (aba Agenda). A lista vem do mais recente para o mais antigo: vá até a última página para ver a primeira sessão. |
| Pacientes Recorrentes | Pacientes do período que já tinham sessão registrada antes do início do período. | Mesma consulta acima (primeira sessão anterior ao início do período). |
| Dias de Antecedência (média) | Média de dias entre a data de inclusão do agendamento e a data da sessão (veja a seção própria acima). | O card não abre lista, mas as listas dos cards de sessões e do botão Ver sessões trazem as colunas Inclusão e Antecedência (dias): some a coluna e divida pelo número de linhas. |
| Ocupação de Horários (antes "Taxa de Ocupação") | Horários com paciente ÷ horários disponíveis × 100 (o card mostra, por exemplo, "81 de 108"). Quando há mais de um paciente no mesmo horário e profissional (terapia de grupo), o horário conta uma vez. Capacidade = horários configurados para os profissionais, descontados os feriados. Clique no card para ver a evolução da ocupação dos últimos 6 meses. | Agenda → Horários (escolha o profissional) lista os horários semanais/avulsos configurados. A capacidade é a soma desses horários ao longo dos dias do período. Não há tela que já traga o total. |

![Agenda → Horários (Profissional 01, Setembro/2026): em Horários cadastrados, cada dia da semana mostra os horários do profissional; a capacidade do card soma esses horários pelos dias do período.](42-prof-horarios.png)

_Agenda → Horários (Profissional 01, Setembro/2026): em Horários cadastrados, cada dia da semana mostra os horários do profissional; a capacidade do card soma esses horários pelos dias do período._

> ⚠️ Taxa de Ocupação: como só as sessões registradas entram no numerador, a taxa fica baixa em meses em andamento (7,1% em Setembro, com muitas sessões ainda pendentes). Férias ou bloqueios de um profissional específico não são descontados da capacidade — só feriados cadastrados em Configurações → Feriados (isso já aparece no tooltip do card).

## Gráficos

| Gráfico | O que mostra | Como conferir |
|---|---|---|
| Sessões Registradas por Status (pizza) | Presentes, Ausentes, Ausência Justificada e Remarcações, com a quantidade de sessões escrita em cada fatia. As fatias de Desmarcação foram retiradas: esses status não gravam data e nunca apareciam. | Mesmas contagens da Agenda por status (Filtros → Sessão n). |
| Evolução Diária | Presentes e Ausentes de cada dia do período. | Agenda → Filtros → campo Data (um dia) + Sessão n = PRESENTE/AUSENTE; ou Relatório "Marcação sessão dia" (Agenda → Relatórios). |
| Sessões por Faixa Etária | Sessões por idade do paciente na data da sessão (0–10, 11–20, 21–30, 31–40, 41+). | Sem tela de conferência; usa a data de nascimento do cadastro do paciente. |

![Gráficos de pizza (status) e de linha (evolução diária).](11-graficos.png)

_Gráficos de pizza (status) e de linha (evolução diária)._

## Tabelas do Dashboard

| Tabela | O que mostra | Como conferir |
|---|---|---|
| Por Profissional | Sessões, Presentes e Ausentes de cada profissional. | Agenda → Filtros → Profissionais (marque um) + Sessão n; ou relatório Agenda - Qtd Marcação (uma linha por profissional). |
| Por Especialidade | Sessões registradas por especialidade. | Agenda: a coluna Espec. tem filtro no cabeçalho; combine com Sessão n. |
| Particular x Convênio | Sessões particulares × demais (sem marcação de Particular conta como Convênio). | Agenda → Filtros → Particular (Sim/Não) + Sessão n. |
| Por Operadora | Sessões por convênio/operadora. | Agenda: coluna Plano (filtro no cabeçalho) + Sessão n. |
| Por Método / Por Programa | Só aparecem se a clínica usa Método/Programa; contam sessões que têm essa informação. | Agenda → Filtros → Método (e coluna de programa, se habilitada). |
| Dias e Horários Mais Concorridos | Top 10 de dia da semana + horário com mais sessões registradas. | Agenda: filtros de cabeçalho Dia e Hora (ou Filtros → Dias) + Sessão n. Lembre: o Dashboard conta sessões; a grade conta linhas. |

![Tabelas Por Profissional, Por Especialidade, Particular x Convênio e Por Operadora.](12-tabelas-profissional-especialidade.png)

_Tabelas Por Profissional, Por Especialidade, Particular x Convênio e Por Operadora._

## Faturamento por Convênio: de onde vem e como conferir

> ⚠️ Este é o único quadro que não usa a data da sessão. O período filtra a data do pagamento (baixa) registrado no Financeiro. Uma sessão de um mês pode ser paga em outro.

De onde vem: só entram guias de faturamento (Doc. Faturamento) que já tiveram baixa em Contas a Receber dentro do período. Valor Faturado = valor da guia faturada; Valor Recebido = soma das baixas (valor pago) dessa conta. Guias faturadas sem nenhuma baixa no período não aparecem.

![Quadro Faturamento por Convênio (01/01 a 30/09/2026): nos dados de teste não há guia faturada com baixa no período, então o quadro mostra "Nenhum recebimento de guia no período".](43-faturamento-corrigido.png)

_Quadro Faturamento por Convênio (01/01 a 30/09/2026): nos dados de teste não há guia faturada com baixa no período, então o quadro mostra "Nenhum recebimento de guia no período"._

Como conferir hoje: (1) Doc. Faturamento → Listar (botão "Listar Últimos" ou "Filtros") mostra as guias: número, paciente, emissão, sessões, status, localização e a coluna Faturamento; (2) Relatórios → Financeiro - Recebimentos (Contas a Receber), com Filtros → Data inicial/final = o período do Dashboard, lista as baixas (data, forma, valor original, valor pago) com o total no rodapé.

Como ler o quadro: cada linha é uma operadora, com o Valor Faturado das guias que tiveram baixa no período e o Valor Recebido dessas baixas. Nos dados de teste usados neste manual não há guia faturada com baixa entre 01/01 e 30/09/2026, por isso o quadro aparece vazio; quando houver, o total da linha deve ser igual à soma das baixas da guia no relatório Financeiro - Recebimentos.

> ⚠️ Correção realizada nesta revisão: o quadro estava somando o valor faturado da guia uma vez para cada baixa (uma guia de R$ 1.223,00 com 3 baixas aparecia como R$ 3.669,00). Já corrigido: agora cada guia é contada uma única vez. Conferência por operadora: o relatório Financeiro - Recebimentos agora tem a coluna e o filtro Operadora (pela guia faturada), e o Relatório Guia Faturamento tem a opção Agrupar por Operadora.

## Previsto no mês da agenda: sessões previstas, passadas sem marcação e desmarcadas

Logo abaixo do aviso, uma faixa de quatro cards mostra o previsto no mês da agenda: Sessões Previstas (soma das sessões de todos os agendamentos do mês), Sessões passadas sem marcação (sessões cuja data já passou e que continuam em branco, com o percentual entre parênteses), Desmarcadas pelo Paciente e Desmarcadas pelo Profissional. Esses números vêm do status de cada sessão do agendamento, e por isso não dependem de haver uma data gravada.

![Exemplo (Setembro/2026): 76 sessões previstas, 69 em branco, 0 desmarcadas pelo paciente e 0 pelo profissional. A imagem é do layout anterior, em que o segundo card se chamava "Sessões Pendentes (sem marcação)"; hoje ele se chama "Sessões passadas sem marcação" e mostra também o percentual.](48-dashboard-previstas.png)

_Exemplo (Setembro/2026): 76 sessões previstas, 69 em branco, 0 desmarcadas pelo paciente e 0 pelo profissional. A imagem é do layout anterior, em que o segundo card se chamava "Sessões Pendentes (sem marcação)"; hoje ele se chama "Sessões passadas sem marcação" e mostra também o percentual._

> ⚠️ Cuidados: (1) esses quatro cards são sempre por mês da agenda; se o período informado não for de meses fechados (por exemplo, 10 a 20 de setembro), eles mostram o mês inteiro, e a tela avisa isso. (2) Como conferir: Sessões Previstas = coluna "Qtde. Sessões" do relatório Agenda - Qtd Marcação (76 em Setembro). (3) Sessões Previstas e Sessões Registradas nem sempre fecham exatamente com as sem marcação, porque remarcações e lançamentos fora do dia previsto entram de forma diferente (em Setembro fecha: 69 em branco + 7 registradas = 76 previstas). Use como referência, não como igualdade contábil. (4) Só contam como "sem marcação" as sessões cuja data já passou; sessões futuras em branco não entram. No sistema, a situação em branco ("Selecione") e a antiga opção "****" são a mesma coisa: sem marcação; a opção "****" deixou de existir na tela da sessão e as sessões antigas passaram a aparecer em branco.

## Quanto já foi marcado: presença, ausência e sem marcação (somam 100%)

As taxas de presença e de absenteísmo olham só as sessões que já foram marcadas. Para você saber quanto da agenda passada ainda está sem marcação, logo abaixo das taxas o Dashboard mostra o bloco Presença, ausência e sem marcação, com quatro cards que somam 100%: Presentes, Ausentes, Ausências justificadas e Sem marcação, cada um com o percentual e a quantidade (por exemplo, "6 de 57"). A base é o card Sessões Passadas do Mês: as sessões do mês da agenda que já foram marcadas ou cuja data já passou (sessões futuras ficam de fora; desmarcações e remarcações também). Clicar em Presentes ou Ausentes abre a lista das sessões.

| Exemplo (uma clínica em Outubro/2026) | Sessões | % das passadas |
|---|---|---|
| Presentes | 6 | 10,5% |
| Ausentes | 1 | 1,8% |
| Ausências justificadas | 0 | 0% |
| Sem marcação | 50 | 87,7% |
| Total de sessões passadas | 57 | 100% |

Neste exemplo, a Taxa de Presença do topo mostra 85,7% (6 de 7 sessões marcadas), mas só 12,3% das sessões passadas estão marcadas. Por isso, quando menos de 50% das sessões passadas do mês estão marcadas, aparece um aviso amarelo logo abaixo das taxas: "Só X% das sessões passadas do mês da agenda estão marcadas (N de M). As taxas de presença e de absenteísmo acima valem só para essas sessões e podem não representar a clínica."

> ⚠️ Como usar: antes de tirar conclusões da Taxa de Presença, confira o bloco Presença, ausência e sem marcação. Se a maior parte está em Sem marcação, peça à recepção ou aos profissionais para registrar Presente/Ausente na Agenda. Se, ao contrário, quase tudo está como Presente e quase nada como Ausente, vale conferir se as marcações estão sendo feitas uma a uma, e não em lote no fim do mês.

## Card "Agendamentos com sessões diferentes do esperado"

Abaixo dos cards do previsto no mês aparece um card que mostra quantos agendamentos semanais têm uma quantidade de sessões diferente da esperada para o mês, no formato "X de Y agendamentos semanais (Z%)". A quantidade esperada é o número de vezes que o dia da semana do agendamento ocorre no mês, descontando os feriados cadastrados pela clínica. Abaixo do número o card separa os que têm sessões a menos (informando quantos têm só 1 sessão e quantos têm 2 ou mais) e os que têm sessões a mais.

> ⚠️ Por que há tantos? A agenda de um mês é criada copiando a do mês anterior, com a mesma quantidade de sessões. Como um mês tem 4 e outro 5 ocorrências do mesmo dia da semana (por exemplo, 5 segundas), a diferença aparece sem ser um erro de cadastro. Os agendamentos de 1 sessão costumam ser marcações pontuais, e não erro. Quando o período é de um único mês, o card traz o atalho Ver e ajustar, que abre a tela Divergência Sessões desse mês (veja o manual Divergências de Sessão e Fechar mês da Agenda).

## Como ver quais sessões compõem cada número (novo)

Cada número do Dashboard pode ser aberto para mostrar as sessões que o formam. Clique em um dos cards (Sessões Registradas, Pacientes, Taxa de Presença, Taxa de Absenteísmo), em uma linha das tabelas Por Profissional, Por Especialidade ou Por Operadora, ou em Particular / Convênio. Para ver todas as sessões do período, use o botão Ver sessões ao lado de Buscar. A lista usa exatamente o mesmo critério do painel, então o total da lista é sempre igual ao número clicado.

![Ao clicar em Taxa de Presença (Setembro/2026): as 3 sessões presentes, com paciente, profissional, especialidade, operadora, data de inclusão e dias de antecedência.](44-dashboard-drilldown.png)

_Ao clicar em Taxa de Presença (Setembro/2026): as 3 sessões presentes, com paciente, profissional, especialidade, operadora, data de inclusão e dias de antecedência._

## Listas de conferência dos demais cards

Os cards que não são sessões também abrem uma lista, com o mesmo critério do painel: Pacientes Novos e Pacientes Recorrentes (paciente, data da primeira sessão de toda a história e sessões no período), Taxa de Ocupação (cada horário de profissional que compõe a capacidade, com data, dia da semana, profissional, horário e se é fixo ou avulso) e as linhas do quadro Faturamento por Convênio (uma linha por conta a receber, com quantidade de guias, valor faturado e valor recebido no período).

![Pacientes Novos (Setembro/2026): 1 paciente, cuja primeira sessão de toda a história cai dentro do período.](45-drilldown-novos.png)

_Pacientes Novos (Setembro/2026): 1 paciente, cuja primeira sessão de toda a história cai dentro do período._

![Taxa de Ocupação: a lista tem 99 linhas, uma para cada horário disponível; esse é o denominador da taxa (7 de 99).](46-drilldown-capacidade.png)

_Taxa de Ocupação: a lista tem 99 linhas, uma para cada horário disponível; esse é o denominador da taxa (7 de 99)._

> ⚠️ Como conferir: o número de linhas de cada lista (mostrado no título) deve ser igual ao número do card. Se algum horário da capacidade não deveria contar (por exemplo, um profissional em férias), ele aparece na lista e pode ser identificado ali.

Use o botão Exportar CSV para levar a lista ao Excel. Colunas: Data, Sessão, Paciente, Idade, Profissional, Especialidade, Operadora, Particular, Método, Programa, Status, Data de inclusão e Dias de antecedência. A coluna Dias de antecedência é a que permite conferir o card "Dias de Antecedência (média)".

## Evolução de presenças e ausências por agenda (novo)

Abaixo dos gráficos do período existe o quadro Evolução de Presenças e Ausências por Agenda. Ele não depende do período escolhido acima: usa uma janela própria (os últimos meses ou semanas) para mostrar se a presença está melhorando ou piorando ao longo do tempo.

| Opção | O que faz |
|---|---|
| Periodicidade | Mensal (uma coluna por mês de agenda) ou Semanal (uma coluna por semana). |
| Últimos | Quantos períodos mostrar: 3, 6, 12 ou 24 meses (ou o equivalente em semanas). |
| Agrupar por | Geral, Especialidade, Particular / Convênio, Operadora, Método, Programa ou Profissional. Com um agrupamento, o gráfico traz uma linha por grupo (os maiores) e a tabela traz todos. |
| Indicador | Taxa de presença, Taxa de ausência (só faltas) ou Taxa de ausência (com justificadas). |

![Evolução mensal da taxa de presença (Geral): linha do tempo e tabela, com a variação em pontos percentuais (p.p.) em relação ao período anterior.](E01-evolucao-geral.png)

_Evolução mensal da taxa de presença (Geral): linha do tempo e tabela, com a variação em pontos percentuais (p.p.) em relação ao período anterior._

Cada célula da tabela mostra a taxa do período e, embaixo, a variação em pontos percentuais (seta verde quando melhora, vermelha quando piora). Um asterisco (*) marca o período em andamento, cuja taxa ainda é parcial. As taxas usam só as sessões com desfecho registrado (presente, ausente e ausência justificada): desmarcadas e sem status ficam de fora. Clique em uma célula para ver as sessões que a compõem.

![Mesma evolução agrupada por Especialidade: uma linha por grupo.](E02-evolucao-especialidade.png)

_Mesma evolução agrupada por Especialidade: uma linha por grupo._

![Periodicidade Semanal: uma coluna por semana, útil para acompanhar a rotina de perto.](E03-evolucao-semanal.png)

_Periodicidade Semanal: uma coluna por semana, útil para acompanhar a rotina de perto._

> ⚠️ Períodos sem sessões com desfecho aparecem com um traço (-). Isso não significa 0% de presença: significa que não houve dado para calcular.

## Evolução da ocupação de horários

Ao clicar no card Ocupação de Horários, abre a janela Evolução da ocupação de horários — últimos 6 meses, com o gráfico da ocupação e uma tabela por mês: horários ocupados, disponíveis, ocupação e a variação em pontos percentuais (e, entre parênteses, a variação relativa) em relação ao mês anterior e ao primeiro mês da série. Serve para ver se a agenda está enchendo ou esvaziando. Meses sem agenda aparecem com 0 horários.

![Evolução da ocupação de horários: gráfico e tabela com a variação em pontos percentuais.](N05b-ocupacao-historico.png)

_Evolução da ocupação de horários: gráfico e tabela com a variação em pontos percentuais._

## Apurar operadoras (faturamento por convênio)

No quadro Faturamento por Convênio (por data de recebimento, não por data da sessão), o botão Apurar operadoras abre a apuração do faturamento por operadora da competência. O quadro mostra, por operadora, o valor faturado e o valor recebido das guias recebidas no período; sem recebimento de guia, aparece "Nenhum recebimento de guia no período".

![Tabelas do final da tela e o quadro Faturamento por Convênio, com o botão Apurar operadoras.](N10-faturamento.png)

_Tabelas do final da tela e o quadro Faturamento por Convênio, com o botão Apurar operadoras._

## Quadro resumo: onde conferir cada informação

| Informação do Dashboard | Onde conferir | Observação |
|---|---|---|
| Sessões Registradas, Presentes, Ausentes, Taxas | Agenda → Acessar → Filtros (Sessão 1 a 5) | Somar as 5 colunas; repetir por mês. |
| Por profissional / status | Relatórios → Agenda - Qtd Marcação | TOTAL do mês inteiro; "Ausência Justificada" em coluna própria. |
| Cards/contagens de um mês | Relatórios → Relatório Agenda (Agenda → botão Relatório) | Mostra Presentes/Ausentes/desmarcações do mês da agenda. |
| Presença de um dia | Relatórios → Presença Diária (por data de marcação) | A data é a do registro da marcação, não a da sessão. |
| Pacientes Novos/Recorrentes | Relatórios → Histórico do Paciente → aba Agenda | Ir à última página para ver a 1ª sessão. |
| Taxa de Ocupação (capacidade) | Agenda → Horários | Somar horários × dias; descontar feriados. |
| Faturamento por Convênio | Doc. Faturamento → Listar + Relatórios → Financeiro - Recebimentos | Sem agrupamento por operadora. |
| Taxa de Absenteísmo | Card → lista Ausentes; Agenda → Filtros; Relatório Agenda - Qtd Marcação | Ausentes ÷ (Presentes + Ausentes). |
| Dias de Antecedência | Dashboard → lista de um card de sessões ou Ver sessões | Colunas Inclusão e Antecedência (dias); média = soma ÷ nº de linhas. Não há outra tela com a data de inclusão. |
| Faixa etária | — (sem tela) | Idade calculada na data da sessão. |

## Diferenças entre o Dashboard e as telas da Agenda

| Ponto | Dashboard | Telas da Agenda / relatórios |
|---|---|---|
| Período | Intervalo livre de datas (data da sessão). | Um mês de Agenda por vez. |
| O que conta | Sessões com data registrada (Presente, Ausente, Justificada, Remarcação). | Agenda mostra todas as linhas; "Qtd Marcação" conta sessões previstas. |
| Ausente | Só status AUSENTE. | Qtd Marcação separa AUSENTE e Ausência Justificada. |
| Totais | Do período inteiro. | Qtd Marcação: TOTAL do período inteiro. |

> ⚠️ Previsão de melhorias: foi elaborado um plano para criar relatórios que permitam conferir todos os números do Dashboard diretamente (sessões por período, pacientes novos, capacidade e faturamento por convênio), além de decidir se o Dashboard deve passar a contar também as sessões agendadas e desmarcadas. Enquanto isso, use os caminhos acima.
