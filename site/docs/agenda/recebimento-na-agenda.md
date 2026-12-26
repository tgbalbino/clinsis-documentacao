# Recebimento na Agenda

Nos atendimentos particulares, o pagamento do paciente ou do responsável pode ser recebido direto na linha da agenda. O sistema gera a Conta a Receber já com a baixa, emite o recibo e marca na agenda o que foi pago. Rotina diária da recepção.

## Documentação em PDF

- [📄 Manual em PDF](../assets/Recebimento-na-Agenda/Documentacao_Recebimento_na_Agenda_Simplificado.pdf)

## Vídeo narrado

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;"><iframe src="https://www.youtube.com/embed/qHvfqYF1ZMA?rel=0" title="Vídeo narrado" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>

[Abrir no YouTube](https://youtu.be/qHvfqYF1ZMA)

## Conteúdo completo do manual

---


_Como receber um atendimento particular direto da linha da agenda_

Versão 1.0 — 26/12/2026

Nos atendimentos particulares, o pagamento do paciente ou do responsável pode ser recebido na própria Agenda. O ClinSis gera o título no Contas a Receber já com a baixa, lança o valor na conta financeira e marca na linha da agenda o que já foi pago.


---

## Antes de começar

Permissão. O administrador já pode receber. Para os demais usuários, em Cadastros → Acessos → Permissões clique em Adicionar na linha Permite receber atendimento particular pela agenda. O usuário precisa reabrir a agenda para o botão aparecer.


Valor do atendimento. A janela já traz o valor cadastrado em Configurações → Tab. Cobrança. Vale primeiro o valor do profissional na especialidade e, se não houver, o da especialidade. Um valor cadastrado para o tipo de marcação tem prioridade sobre "Todos os tipos".


Campos já preenchidos (opcional, recomendado). Em Configurações → Parâmetros é possível definir o plano de contas, o centro de custo, a conta financeira e a forma de pagamento que já vêm escolhidos. Sem eles, o sistema usa os do Check-in, quando existirem, e o usuário escolhe o restante a cada recebimento.


## Como receber

Na Agenda, abra o menu de opções (três pontos) da linha e clique em Receber. A opção aparece apenas em atendimentos particulares.


Na janela, confira:

| Campo | Como preencher |
|---|---|
| Sessões | Marque as sessões que estão sendo pagas; pode marcar várias. Se houver só uma sessão, ela já vem marcada. O valor de cada uma pode ser alterado. |
| Quem está pagando | O próprio paciente ou um responsável cadastrado para ele. |
| Data do recebimento | Vem com a data de hoje. |
| Desconto | Aceito somente quando o pagamento quita o total. |
| Plano de contas e centro de custo | Vêm preenchidos pelos parâmetros. |
| Forma de pagamento, valor e conta financeira | O valor acompanha as sessões marcadas. A conta financeira é onde o dinheiro entra. |


Clique em Receber. Depois de gravar, o botão Recibo gera o comprovante em nome de quem pagou.


## Duas formas de pagamento e pagamento parcial

Use + Outra forma de pagamento para dividir o valor, por exemplo parte em dinheiro e parte em Pix. Se a soma for menor que o total, a janela mostra quanto fica em aberto no Contas a Receber. O restante é recebido depois por lá, em Financeiro → Movimentos → Contas a Receber.


## O que a linha da agenda mostra

| Selo | Significado |
|---|---|
| Pago | Todas as sessões da linha estão pagas. |
| Pago 1/4 | Parte das sessões está paga (neste exemplo, 1 de 4). |
| Parcial | Há recebimento, mas falta pagar parte do valor. |
| Em aberto | O título existe, sem nenhum pagamento ativo (por exemplo, depois de um estorno). |


## Quando não há valor cadastrado

Se não houver valor para o atendimento, a janela avisa. Digite o valor na sessão ou cadastre-o em Configurações → Tab. Cobrança para que venha preenchido nas próximas vezes.


## Como conferir

Em Financeiro → Movimentos → Contas a Receber, o título aparece com o número de documento começado por AG (mês e ano), em nome do paciente, como Baixada ou Aberto com o saldo restante.


Em Relatórios → Contas Receber - Recebimentos, cada forma de pagamento aparece em uma linha.


## Recebi errado: como estornar

O estorno é feito no Contas a Receber: abra o botão verde $ do título, vá em Histórico / Estornos, clique na lixeira vermelha e informe o motivo. O lançamento continua no histórico.



A linha da agenda passa a mostrar Em aberto. Para receber de novo o mesmo título, lance a baixa no Contas a Receber. Para voltar a receber pela agenda, cancele o documento (botão amarelo de alterar → Cancelar documento): as sessões ficam liberadas.


## Avisos e bloqueios

| Situação | O que acontece |
|---|---|
| Atendimento não particular | A opção Receber não aparece. |
| Especialidade cobrada por paciente | O recebimento pela agenda não é permitido. |
| Paciente com contrato ativo | Aviso para conferir se o atendimento já não está no contrato. |
| Sessão já recebida | Fica travada, sem poder ser marcada de novo. |
| Valor pago maior que o total | O recebimento é recusado. |
