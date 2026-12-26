# Divergências de Sessão e Fechar Mês da Agenda

_Como acertar a quantidade de sessões de cada mês e como marcar como Ausente o que ficou em branco_

## Documentação em PDF

- [📄 Manual em PDF](../assets/Divergencias-e-Fechamento-do-Mes/Documentacao_Divergencias_e_Fechamento_do_Mes_Simplificado.pdf)

## Vídeo narrado

*Vídeo em processo de publicação — o link será adicionado aqui assim que estiver disponível no YouTube.*

## Conteúdo completo do manual

---


_Como acertar a quantidade de sessões de cada mês e como marcar como Ausente o que ficou em branco_

Versão 1.0 — 26/12/2026

Este manual explica duas telas da Agenda que ajudam a deixar o mês em ordem. A primeira, Divergência Sessões, mostra os agendamentos semanais cuja quantidade de sessões não bate com o que o mês realmente tem (um mês pode ter 4 segundas-feiras, outro 5) e permite ajustar de uma vez. A segunda, Fechar mês, serve para um mês que já terminou: ela marca como Ausente todas as sessões que ficaram em branco, com a data certa de cada uma, respeitando os feriados cadastrados. Os dois recursos ficam em Agenda → Mais ações, na linha de cada mês.

---

## Onde encontrar

Abra o menu Agenda. Na linha do mês, clique em Mais ações. Aparecem, entre outras, as opções Divergência Sessões e Fechar mês. As duas ficam disponíveis para os perfis de atendimento e administrador; o profissional não vê nem usa esses recursos.

## Parte 1 — Divergência Sessões

## O que é uma divergência

Cada agendamento semanal (aquele que se repete por dia da semana) tem uma quantidade de sessões. Para um mês, a quantidade esperada é o número de vezes que aquele dia da semana acontece no mês — por exemplo, 5 segundas-feiras em outubro de 2026 — menos os feriados cadastrados que caem naquele dia da semana. Quando a quantidade do agendamento é diferente da esperada, ele aparece na lista de divergências.

> ⚠️ Por que isso acontece? A agenda de um mês é criada copiando a do mês anterior, com a mesma quantidade de sessões. Se o mês anterior tinha 4 segundas e o novo tem 5, a diferença aparece sem ser um erro de cadastro. Agendamentos com apenas 1 sessão costumam ser marcações pontuais de propósito: confira antes de ajustar.

## Aviso de feriados do mês

No alto da tela, quando o mês tem feriados cadastrados em Configurações → Feriados, aparece um aviso azul listando cada um com a data, o dia da semana e o nome (por exemplo, "12/10 (Segunda) Nossa Senhora Aparecida"). As sessões esperadas já descontam esses dias: se há um feriado numa segunda-feira de um mês com 4 segundas, as segundas passam a esperar 3 sessões. Para o feriado valer, ele precisa estar cadastrado na clínica.

## Como usar

| Passo | O que fazer |
|---|---|
| 1 | Em Agenda → Mais ações, na linha do mês, escolha Divergência Sessões. |
| 2 | Leia o aviso de feriados (se houver) e a lista: Profissional, Paciente, Dia, Hora, Sessões (quantidade atual) e Sessões Esperadas. |
| 3 | Para ajustar um agendamento, clique em Ajustar e confirme: a quantidade passa a ser a esperada. |
| 4 | Para ajustar vários de uma vez, marque os agendamentos (ou a caixa do cabeçalho para marcar todos) e clique em Ajustar Seleção. |
| 5 | Acompanhe a mensagem de resultado. A lista é recarregada e os agendamentos ajustados saem dela. |

> ⚠️ Ajuste em lote: o sistema ajusta os agendamentos marcados em blocos, de forma rápida e sem esperas entre um e outro. Se, depois que você abriu a lista, outra pessoa alterou a quantidade de sessões de algum agendamento, ele não é alterado e o sistema avisa quantos ficaram de fora. Nesse caso, confira a lista atualizada e ajuste de novo, se for o caso.

> ⚠️ Atenção: quando a quantidade esperada para um dia da semana fica em zero (por exemplo, o único domingo do mês é feriado), o agendamento não pode ser ajustado para 0 por esta tela; remova ou ajuste esse agendamento pela própria Agenda.

## Parte 2 — Fechar mês da agenda

## Para que serve

Ao fim do mês, é comum sobrarem sessões em branco: ninguém marcou Presente nem Ausente. Isso atrapalha os relatórios e o Dashboard. O Fechar mês marca como Ausente todas essas sessões de uma vez, só nos agendamentos semanais de um mês já encerrado, e grava o histórico como se a marcação tivesse sido feita à mão.

| Regra | Como funciona |
|---|---|
| Só mês encerrado | A lista de agendas traz apenas meses que já terminaram. O mês corrente e os futuros não podem ser fechados. |
| Só agendamentos semanais | Agendamentos marcados por data específica não são alterados. |
| O que vira Ausente | Cada sessão que está em branco (mostrada como "Selecione", ou "****" nas agendas antigas). |
| Data da ausência | A data esperada da sessão no mês: a Sessão 2 de uma segunda-feira recebe a data da 2ª segunda-feira do mês, e assim por diante. |
| Feriado | Se a data esperada da sessão é um feriado cadastrado, a sessão continua em branco (inclusive feriado em sábado ou domingo). |
| Sessão que não existe | Se o mês só tem 4 ocorrências do dia, a Sessão 5 não existe e não é marcada. |
| O que não muda | Sessões já marcadas (Presente, Ausente, justificada, desmarcação, remarcação) não são tocadas. |
| Registro | Cada sessão marcada gera o registro de log, igual à marcação manual, e o fechamento fica listado no histórico da tela. |

## Passo a passo

| Passo | O que fazer |
|---|---|
| 1 | Em Agenda → Mais ações, na linha de um mês encerrado, escolha Fechar mês (ou abra a tela e escolha a agenda na lista Agenda (meses encerrados)). |
| 2 | A tela mostra a prévia, sem gravar nada: Sessões a marcar como Ausente, Agendamentos semanais e quantas sessões ficam em branco por feriado. |
| 3 | Confira as tabelas Por profissional e Por dia da semana, o aviso de feriados do mês e, se aparecer, o aviso de divergências de quantidade de sessões. |
| 4 | Clique em Marcar vazias como Ausente. Uma janela mostra o número exato de sessões e agendamentos; confirme. |
| 5 | O sistema marca tudo de uma vez e informa quantas sessões foram marcadas. A prévia é recalculada e o fechamento aparece em Fechamentos desta agenda. |

> ⚠️ Divergências de quantidade: o fechamento usa a quantidade de sessões de cada agendamento como ela está. Se a tela avisar que há divergências no mês, vale ajustá-las antes em Divergência Sessões; mas isso não é obrigatório.

## Desfazer um fechamento

Em Fechamentos desta agenda, cada fechamento ativo tem o botão Desfazer. Ao confirmar, as sessões voltam para em branco e a data da ausência é apagada, mas só das sessões que continuam como Ausente na mesma data. Se alguém alterou uma sessão depois do fechamento (por exemplo, corrigiu para Presente), ela é mantida. O histórico passa a mostrar o fechamento como Desfeito, com a data e a quantidade de sessões revertidas. Um fechamento só pode ser desfeito uma vez.

## Exemplo (ilustrativo)

Agenda de Setembro/2026 de uma clínica, com 23 agendamentos semanais. A prévia mostra 72 sessões a marcar como Ausente. Setembro tem o feriado de 07/09 (segunda-feira) cadastrado: as sessões de segunda que cairiam nesse dia não entram nas 72 e aparecem em "Ficam em branco (feriado)". Depois de confirmar, as 72 sessões ficam como Ausente, cada uma com a data esperada, e o fechamento aparece no histórico. Se o resultado não for o esperado, o botão Desfazer volta tudo para em branco.

## Cuidados antes de fechar um mês

> ⚠️ O Dashboard muda. Todas as sessões em branco passam a ser Ausente: a Taxa de Absenteísmo e o percentual de Ausentes sobem de uma vez, e o percentual de Sem marcação do mês cai para perto de zero. Esse é o resultado esperado, mas avise quem acompanha os números.

> ⚠️ Comece por um mês pequeno e confira a prévia antes de confirmar. Cadastre os feriados do mês em Configurações → Feriados antes de fechar: um feriado cadastrado depois do fechamento não corrige sozinho as sessões que já foram marcadas (use Desfazer e feche de novo).

> ⚠️ Quem pode: apenas os perfis de atendimento e administrador. O profissional não consegue fechar nem desfazer.

## Perguntas frequentes

| Pergunta | Resposta |
|---|---|
| Posso fechar o mês atual? | Não. Só meses que já terminaram. Para o mês em andamento, marque as sessões na própria Agenda. |
| A sessão caiu num feriado que não está cadastrado. E agora? | Cadastre o feriado em Configurações → Feriados. Se já fechou, use Desfazer e feche de novo. |
| Por que sobraram sessões em branco depois de fechar? | Eram de agendamentos marcados por data (não semanais), caíram em feriado ou foram marcadas depois do fechamento. |
| O fechamento apaga marcações que já fiz? | Não. Só sessões em branco são marcadas. Presente, Ausente, justificada, desmarcações e remarcações ficam como estão. |
| Quantas vezes posso fechar a mesma agenda? | Quantas quiser: se não há mais sessões em branco, o sistema avisa que não há nada a marcar. |
