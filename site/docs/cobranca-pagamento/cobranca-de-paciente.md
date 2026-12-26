# Cobrança de Paciente

Calcula e gera, de uma só vez, a cobrança dos pacientes particulares do mês, criando as Contas a Receber correspondentes. Cada especialidade cobra de uma de duas formas: por sessão, pelo valor da Tabela de Valores para Cobrança, ou por paciente, pelo valor do plano escolhido, uma única vez no mês. Possui relatórios sintético e analítico para conferência e proteção contra cobrança em duplicidade.

## Documentação em PDF

- [📄 Manual em PDF](../assets/Cobranca-de-Paciente/Documentacao_Cobranca_de_Paciente_Simplificado.pdf)

## Vídeo narrado

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;"><iframe src="https://www.youtube.com/embed/xd2UaJ63Kh8?rel=0" title="Vídeo narrado" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>

[Abrir no YouTube](https://youtu.be/xd2UaJ63Kh8)

## Conteúdo completo do manual

---


_Calcular e gerar a cobrança do mês dos pacientes particulares, por sessão ou por plano_

Versão 2.0 — 26/12/2026

Cobrança de Paciente calcula, a partir dos atendimentos particulares do mês, quanto cada paciente deve pagar e gera a Conta a Receber correspondente, sem lançar uma conta manual por paciente. A especialidade pode cobrar por sessão (valor da Tabela de Valores para Cobrança) ou por paciente (valor do plano escolhido para ele).


---

## Por sessão ou por paciente

Em Configurações → Especialidade, o campo Forma de cálculo define como cada especialidade é cobrada. A mesma forma vale para o pagamento do profissional.

| Forma de cálculo | Como o valor é calculado | De onde vem o valor |
|---|---|---|
| Por sessão | Cada sessão do mês que entra no filtro é uma unidade a cobrar. | Configurações → Tab. Cobrança |
| Por paciente | O paciente é cobrado uma única vez no mês, independentemente do número de sessões. | Plano (serviço) escolhido para o paciente |


## Configuração para cobrança por sessão: Tab. Cobrança

Em Configurações → Tab. Cobrança ficam os valores por sessão, em três abas:

| Campo / Label na tela | O que é / de onde vem |
|---|---|
| Aba Especialidade | Valor padrão por sessão de cada especialidade, para quem não tem valor específico. |
| Aba Profissional | Valor específico por Profissional e Especialidade, que sobrepõe o padrão. |
| Aba Operadora | Valores por operadora de convênio. |


O botão + cria um valor específico para um tipo de marcação (por exemplo, um preço diferente para Avaliação). A linha "Todos os tipos" continua valendo para os demais. O tipo Retorno, quando habilitado na clínica, não é cobrado.




> ⚠️ O campo Valor Social fica salvo no cadastro, mas não é usado no cálculo da cobrança: o relatório sempre soma pelo campo "Valor".

## Configuração para cobrança por paciente: planos

Cada plano é um serviço em Configurações → Serviços (ex.: Jiu Trimestral, Jiu Semestral), com o seu preço. Em Especialidades relacionadas, marque as especialidades que usam o plano. Sem esse vínculo, o serviço não é oferecido como plano no relatório.



## Relatório de Cobrança de Paciente (sintético)

Em Relatórios → Cobrança de Paciente (sintético), clique em Filtros, escolha a Agenda (mês/ano), marque os Status de sessão que entram na cobrança e clique em Filtrar. Só entram agendamentos Particulares. A coluna Sessões da lista mostra as unidades a cobrar.




## Detalhamento e escolha do plano

A seta em Detalhes abre as linhas do paciente: profissional, especialidade, forma, plano, sessões, unidades a cobrar, valor unitário e valor a receber. Nas linhas Por paciente, escolha o plano em Plano/serviço. A escolha fica gravada para o paciente e a especialidade e volta nos próximos meses.


| Aviso na tela | O que significa |
|---|---|
| Plano pendente | Falta escolher o plano. O paciente não pode ser selecionado para gerar a conta. |
| Conferência OK | O detalhamento soma as mesmas unidades a cobrar e o mesmo valor da linha do paciente. |
| Divergência (amarelo) | As unidades ou o valor do detalhamento não batem com a linha do paciente. Filtre novamente antes de gerar a conta. |

O plano gravado também pode ser consultado no cadastro do paciente, na aba Planos / Cobrança.

## Quais sessões entram na cobrança: o filtro de Status

O sistema olha sessão por sessão e só cobra as que estão em um dos status marcados. Ao abrir o filtro, todos vêm marcados.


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





Na forma Por paciente, basta uma sessão em um status marcado para o plano ser cobrado uma vez.

## Gerando a Conta a Receber

Marque os pacientes e clique em Gerar Conta a Receber. Informe Data de Vencimento (mínimo hoje + 5 dias), Plano de Contas e Centro de Custo, todos obrigatórios, e confirme em Sim / Gerar.




> ⚠️ A conta usa o valor que está na tela, calculado com os Status marcados naquele momento. Confira o filtro antes de gerar. Depois de gerada, a conta não muda se o filtro for alterado.

## Onde a conta gerada aparece

A conta vai para Contas a Receber com o paciente, o Plano de Contas, o Centro de Custo e o valor. Ela nasce Em Aberto: o recebimento é lançado depois, dando baixa quando o dinheiro entrar.


## Relatório analítico

O relatório de Cobrança de Paciente analítico mostra uma linha por Paciente, Profissional e Especialidade, com Forma, Plano/serviço, Sessões, Unidades a cobrar e valores. É a tela de conferência antes de gerar a cobrança; a geração é feita pelo sintético.



## Proteção contra cobrança em duplicidade

Depois que a conta é gerada para um paciente naquela Agenda, o relatório mostra "Conta a receber gerada" e esconde a seleção dele. Ele só volta a ser selecionável se a conta for cancelada.

