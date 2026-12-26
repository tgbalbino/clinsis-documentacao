# Recebimento na Agenda

_Como receber um atendimento particular direto da linha da agenda_

Versão 1.0 — 26/12/2026

Nos atendimentos particulares, o pagamento do paciente ou do responsável pode ser recebido na própria Agenda. O ClinSis gera o título no Contas a Receber já com a baixa, lança o valor na conta financeira e marca na linha da agenda o que já foi pago.

Assista ao vídeo narrado desta rotina: [https://youtu.be/XA8oCtDjmZ4](https://youtu.be/XA8oCtDjmZ4)

---

## Antes de começar

Permissão. O administrador já pode receber. Para os demais usuários, em Cadastros → Acessos → Permissões clique em Adicionar na linha Permite receber atendimento particular pela agenda. O usuário precisa reabrir a agenda para o botão aparecer.

![Permissões do usuário: a linha do recebimento pela agenda.](03-permissao.png)

_Permissões do usuário: a linha do recebimento pela agenda._

Valor do atendimento. A janela já traz o valor cadastrado em Configurações → Tab. Cobrança. Vale primeiro o valor do profissional na especialidade e, se não houver, o da especialidade. Um valor cadastrado para o tipo de marcação tem prioridade sobre "Todos os tipos".

![Tabela de valores para cobrança, por especialidade.](02-tab-cobranca.png)

_Tabela de valores para cobrança, por especialidade._

Campos já preenchidos (opcional, recomendado). Em Configurações → Parâmetros é possível definir o plano de contas, o centro de custo, a conta financeira e a forma de pagamento que já vêm escolhidos. Sem eles, o sistema usa os do Check-in, quando existirem, e o usuário escolhe o restante a cada recebimento.

![Parâmetros do recebimento pela agenda.](01-parametros.png)

_Parâmetros do recebimento pela agenda._

## Como receber

Na Agenda, abra o menu de opções (três pontos) da linha e clique em Receber. A opção aparece apenas em atendimentos particulares.

![Menu da linha da agenda com a opção Receber.](04-menu-receber.png)

_Menu da linha da agenda com a opção Receber._

Na janela, confira:

| Campo | Como preencher |
|---|---|
| Sessões | Marque as sessões que estão sendo pagas; pode marcar várias. Se houver só uma sessão, ela já vem marcada. O valor de cada uma pode ser alterado. |
| Quem está pagando | O próprio paciente ou um responsável cadastrado para ele. |
| Data do recebimento | Vem com a data de hoje. |
| Desconto | Aceito somente quando o pagamento quita o total. |
| Plano de contas e centro de custo | Vêm preenchidos pelos parâmetros. |
| Forma de pagamento, valor e conta financeira | O valor acompanha as sessões marcadas. A conta financeira é onde o dinheiro entra. |

![Uma sessão marcada, com o valor e os demais campos preenchidos.](05-janela-preenchida.png)

_Uma sessão marcada, com o valor e os demais campos preenchidos._

Clique em Receber. Depois de gravar, o botão Recibo gera o comprovante em nome de quem pagou.

![Recebimento gravado, com o botão Recibo.](06-recibo.png)

_Recebimento gravado, com o botão Recibo._

## Duas formas de pagamento e pagamento parcial

Use + Outra forma de pagamento para dividir o valor, por exemplo parte em dinheiro e parte em Pix. Se a soma for menor que o total, a janela mostra quanto fica em aberto no Contas a Receber. O restante é recebido depois por lá, em Financeiro → Movimentos → Contas a Receber.

![R$ 64,00 em duas sessões: R$ 20,00 em dinheiro, R$ 30,00 em Pix e R$ 14,00 em aberto.](07-duas-formas-parcial.png)

_R$ 64,00 em duas sessões: R$ 20,00 em dinheiro, R$ 30,00 em Pix e R$ 14,00 em aberto._

## O que a linha da agenda mostra

| Selo | Significado |
|---|---|
| Pago | Todas as sessões da linha estão pagas. |
| Pago 1/4 | Parte das sessões está paga (neste exemplo, 1 de 4). |
| Parcial | Há recebimento, mas falta pagar parte do valor. |
| Em aberto | O título existe, sem nenhum pagamento ativo (por exemplo, depois de um estorno). |

![Selos na linha da agenda, ao lado do nome do paciente.](08-selos.png)

_Selos na linha da agenda, ao lado do nome do paciente._

## Quando não há valor cadastrado

Se não houver valor para o atendimento, a janela avisa. Digite o valor na sessão ou cadastre-o em Configurações → Tab. Cobrança para que venha preenchido nas próximas vezes.

![Aviso de atendimento sem valor cadastrado (aqui também há o aviso de contrato ativo).](09-sem-valor.png)

_Aviso de atendimento sem valor cadastrado (aqui também há o aviso de contrato ativo)._

## Como conferir

Em Financeiro → Movimentos → Contas a Receber, o título aparece com o número de documento começado por AG (mês e ano), em nome do paciente, como Baixada ou Aberto com o saldo restante.

![Os dois recebimentos no Contas a Receber.](10-contas-a-receber.png)

_Os dois recebimentos no Contas a Receber._

Em Relatórios → Contas Receber - Recebimentos, cada forma de pagamento aparece em uma linha.

![Relatório de Recebimentos.](11-relatorio-recebimentos.png)

_Relatório de Recebimentos._

## Recebi errado: como estornar

O estorno é feito no Contas a Receber: abra o botão verde $ do título, vá em Histórico / Estornos, clique na lixeira vermelha e informe o motivo. O lançamento continua no histórico.

![Histórico de recebimentos do título.](12-historico.png)

_Histórico de recebimentos do título._

![O motivo do cancelamento é obrigatório.](13-motivo-estorno.png)

_O motivo do cancelamento é obrigatório._

A linha da agenda passa a mostrar Em aberto. Para receber de novo o mesmo título, lance a baixa no Contas a Receber. Para voltar a receber pela agenda, cancele o documento (botão amarelo de alterar → Cancelar documento): as sessões ficam liberadas.

![Agenda depois do estorno.](14-apos-estorno.png)

_Agenda depois do estorno._

## Avisos e bloqueios

| Situação | O que acontece |
|---|---|
| Atendimento não particular | A opção Receber não aparece. |
| Especialidade cobrada por paciente | O recebimento pela agenda não é permitido. |
| Paciente com contrato ativo | Aviso para conferir se o atendimento já não está no contrato. |
| Sessão já recebida | Fica travada, sem poder ser marcada de novo. |
| Valor pago maior que o total | O recebimento é recusado. |
