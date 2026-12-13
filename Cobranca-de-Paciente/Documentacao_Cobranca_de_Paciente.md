# Cobrança de Paciente

_Calcular e gerar a cobrança do mês dos pacientes particulares, por sessão ou por plano_

Versão 2.0 — 13/12/2026

Cobrança de Paciente calcula, a partir dos atendimentos particulares do mês, quanto cada paciente deve pagar e gera a Conta a Receber correspondente, sem lançar uma conta manual por paciente. A especialidade pode cobrar por sessão (valor da Tabela de Valores para Cobrança) ou por paciente (valor do plano escolhido para ele).

Assista ao vídeo narrado desta rotina: [https://youtu.be/ViW55USFc6I](https://youtu.be/ViW55USFc6I)

---

## Por sessão ou por paciente

Em Tabelas Aux. → Especialidade, o campo Forma de cálculo define como cada especialidade é cobrada. A mesma forma vale para o pagamento do profissional.

| Forma de cálculo | Como o valor é calculado | De onde vem o valor |
|---|---|---|
| Por sessão | Cada sessão do mês que entra no filtro é uma unidade a cobrar. | Tabelas Aux. → Tab. Cobrança |
| Por paciente | O paciente é cobrado uma única vez no mês, independentemente do número de sessões. | Plano (serviço) escolhido para o paciente |

![Lista de especialidades com a coluna Forma de cálculo. No exemplo, Jiu Jitsu é "Por paciente".](21-especialidade-forma-calculo.png)

_Lista de especialidades com a coluna Forma de cálculo. No exemplo, Jiu Jitsu é "Por paciente"._

## Configuração para cobrança por sessão: Tab. Cobrança

Em Tabelas Aux. → Tab. Cobrança ficam os valores por sessão, em três abas:

| Campo / Label na tela | Origem no banco de dados (fórmula) | Onde é calculado |
|---|---|---|
| Aba Especialidade | Valor padrão por sessão de cada especialidade, para quem não tem valor específico. | ConfigCobrancaEspecPagtoController.cs |
| Aba Profissional | Valor específico por Profissional e Especialidade, que sobrepõe o padrão. | ConfigCobrancaProfEspecPagtoController.cs |
| Aba Operadora | Valores por operadora de convênio. | ConfigCobrancaRepository.cs |

![Aba Especialidade, com a coluna Tipo de Marcação.](00-cobranca-config-especialidade.png)

_Aba Especialidade, com a coluna Tipo de Marcação._

O botão + cria um valor específico para um tipo de marcação (por exemplo, um preço diferente para Avaliação). A linha "Todos os tipos" continua valendo para os demais. O tipo Retorno, quando habilitado na clínica, não é cobrado.

![Nova linha de valor para o tipo Avaliação, antes de salvar.](20-config-valor-por-tipo.png)

_Nova linha de valor para o tipo Avaliação, antes de salvar._

![Aba Profissional: valores específicos por especialidade.](01-cobranca-config-profissional.png)

_Aba Profissional: valores específicos por especialidade._

![Aba Operadora: valores por convênio.](02-cobranca-config-operadora.png)

_Aba Operadora: valores por convênio._

> ⚠️ O campo Valor Social fica salvo no cadastro, mas não é usado no cálculo da cobrança: o relatório sempre soma pelo campo "Valor".

## Configuração para cobrança por paciente: planos

Cada plano é um serviço em Tabelas Aux. → Serviços (ex.: Jiu Trimestral, Jiu Semestral), com o seu preço. Em Especialidades relacionadas, marque as especialidades que usam o plano. Sem esse vínculo, o serviço não é oferecido como plano no relatório.

![Serviços com o preço e as especialidades relacionadas.](22-servicos-lista.png)

_Serviços com o preço e as especialidades relacionadas._

![Cadastro do plano "Jiu Semestral", vinculado à especialidade Jiu Jitsu.](23-servico-especialidades.png)

_Cadastro do plano "Jiu Semestral", vinculado à especialidade Jiu Jitsu._

## Relatório de Cobrança de Paciente (sintético)

Em Relatórios → Cobrança de Paciente (sintético), clique em Filtros, escolha a Agenda (mês/ano), marque os Status de sessão que entram na cobrança e clique em Filtrar. Só entram agendamentos Particulares. A coluna Sessões da lista mostra as unidades a cobrar.

![Tela inicial do relatório sintético.](03-sintetico-inicial.png)

_Tela inicial do relatório sintético._

![Filtro com a Agenda de Outubro/2026.](04-sintetico-filtro-preenchido.png)

_Filtro com a Agenda de Outubro/2026._

![Resultado do exemplo: 6 pacientes, 8 unidades a cobrar, R$ 290,00.](05-sintetico-resultado.png)

_Resultado do exemplo: 6 pacientes, 8 unidades a cobrar, R$ 290,00._

## Detalhamento e escolha do plano

A seta em Detalhes abre as linhas do paciente: profissional, especialidade, forma, plano, sessões, unidades a cobrar, valor unitário e valor a receber. Nas linhas Por paciente, escolha o plano em Plano/serviço. A escolha fica gravada para o paciente e a especialidade e volta nos próximos meses.

![Detalhe do "Paciente 0002": 4 sessões, 1 unidade a cobrar, plano Jiu Semestral.](24-detalhe-plano.png)

_Detalhe do "Paciente 0002": 4 sessões, 1 unidade a cobrar, plano Jiu Semestral._

| Aviso na tela | O que significa |
|---|---|
| Plano pendente | Falta escolher o plano. O paciente não pode ser selecionado para gerar a conta. |
| Conferência OK | O detalhamento soma o mesmo número e o mesmo valor da linha do paciente. |
| Divergência (amarelo) | Hoje aparece também quando há sessões previstas que não entram na cobrança, mesmo com o valor igual. Confira pelas colunas Unidades a cobrar e Valor a receber. |

O plano gravado também pode ser consultado no cadastro do paciente, na aba Planos / Cobrança.

## Quais sessões entram na cobrança: o filtro de Status

O sistema olha sessão por sessão e só cobra as que estão em um dos status marcados. Ao abrir o filtro, todos vêm marcados.

![Lista de Status do filtro, com todos marcados.](13-filtro-status-todos.png)

_Lista de Status do filtro, com todos marcados._

| Status da sessão | Se estiver marcado no filtro, a sessão é cobrada? |
|---|---|
| PRESENTE | Sim. |
| AUSENTE / AUSENTE - JUSTIFICATIVA | Sim. Desmarque se a clínica não cobra faltas. |
| REMARCAÇÃO | Sim. |
| PAC. DESMARCOU / PRO. DESMARCOU | Sim, inclusive as de data futura. Desmarque se a clínica não cobra desmarcações. |
| Sessão sem marcação | Nunca. |

> ⚠️ As desmarcações agora são cobradas quando marcadas no filtro, e elas vêm marcadas por padrão. Se a clínica não cobra desmarcação, desmarque os dois status antes de gerar as contas.

Exemplo (Outubro/2026, ambiente de testes):

| Status marcados | Unidades a cobrar | Valor a receber |
|---|---|---|
| Todos (padrão da tela) | 8 | R$ 290,00 |
| Somente PRESENTE | 5 | R$ 215,00 |
| Somente AUSENTE + AUSENTE - JUSTIFICATIVA | 4 | R$ 190,00 |
| Somente PAC. DESMARCOU + PRO. DESMARCOU | 3 | R$ 165,00 |

![Para cobrar só atendimentos realizados: "Limpar" e marque apenas PRESENTE.](15-filtro-status-somente-presente.png)

_Para cobrar só atendimentos realizados: "Limpar" e marque apenas PRESENTE._

![Somente PRESENTE: 5 unidades, R$ 215,00.](16-sintetico-somente-presente.png)

_Somente PRESENTE: 5 unidades, R$ 215,00._

![Somente as ausências: 4 unidades, R$ 190,00.](17-sintetico-somente-ausentes.png)

_Somente as ausências: 4 unidades, R$ 190,00._

![Somente as desmarcações: 3 unidades, R$ 165,00.](25-sintetico-somente-desmarcacoes.png)

_Somente as desmarcações: 3 unidades, R$ 165,00._

Na forma Por paciente, basta uma sessão em um status marcado para o plano ser cobrado uma vez.

## Gerando a Conta a Receber

Marque os pacientes e clique em Gerar Conta a Receber. Informe Data de Vencimento (mínimo hoje + 5 dias), Plano de Contas e Centro de Custo, todos obrigatórios, e confirme em Sim / Gerar.

![Paciente selecionado na lista.](06-sintetico-linha-selecionada.png)

_Paciente selecionado na lista._

![Janela "Gerar conta a receber".](07-sintetico-modal-gerar-preenchido.png)

_Janela "Gerar conta a receber"._

![Aviso "Contas a receber geradas com sucesso".](08-sintetico-apos-gerar.png)

_Aviso "Contas a receber geradas com sucesso"._

> ⚠️ A conta usa o valor que está na tela, calculado com os Status marcados naquele momento. Confira o filtro antes de gerar. Depois de gerada, a conta não muda se o filtro for alterado.

## Onde a conta gerada aparece

A conta vai para Contas a Receber com o paciente, o Plano de Contas, o Centro de Custo e o valor. Ela nasce Em Aberto: o recebimento é lançado depois, dando baixa quando o dinheiro entrar.

![Conta gerada pela cobrança, com situação "Aberto".](09-conta-a-receber-gerada-pela-cobranca.png)

_Conta gerada pela cobrança, com situação "Aberto"._

## Relatório analítico

O relatório de Cobrança de Paciente analítico mostra uma linha por Paciente, Profissional e Especialidade, com Forma, Plano/serviço, Sessões, Unidades a cobrar e valores. É a tela de conferência antes de gerar a cobrança; a geração é feita pelo sintético.

![Tela inicial do relatório analítico.](10-analitico-inicial.png)

_Tela inicial do relatório analítico._

![Outubro/2026: 32 sessões, 8 unidades a cobrar, R$ 290,00, o mesmo total do sintético.](11-analitico-resultado.png)

_Outubro/2026: 32 sessões, 8 unidades a cobrar, R$ 290,00, o mesmo total do sintético._

## Proteção contra cobrança em duplicidade

Depois que a conta é gerada para um paciente naquela Agenda, o relatório mostra "Conta a receber gerada" e esconde a seleção dele. Ele só volta a ser selecionável se a conta for cancelada.

![Paciente já cobrado, sem a caixa de seleção.](12-sintetico-com-cobrancas-ja-geradas.png)

_Paciente já cobrado, sem a caixa de seleção._
