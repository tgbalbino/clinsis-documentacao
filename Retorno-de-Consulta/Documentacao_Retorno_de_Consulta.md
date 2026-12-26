# Retorno de consulta

_Simulação de marcação de um retorno, do prazo ao relatório_

Versão 1.0 — 26/12/2026

O retorno é a volta do paciente por causa de uma consulta anterior. Ele não gera cobrança nem entra no faturamento. Este guia simula dois retornos: um dentro do prazo e outro fora dele. Nomes e datas são fictícios.

---

# Antes de começar

O retorno precisa estar habilitado para a clínica (opção AG_RETORNO, feita pelo suporte) e vale para a agenda por data. No exemplo, a Dra. Ana Modelo atendeu dois pacientes em 04/01/2027.

## 1. Definir o prazo de retorno

Em Configurações &gt; Prazo de Retorno (somente administrador), informe o prazo padrão da clínica. Depois cadastre as exceções. No exemplo, a clínica usa 30 dias e a Dra. Ana usa 15 dias, com 1 retorno por consulta.

![Prazo padrão de 30 dias e exceção de 15 dias para a Dra. Ana](scripts/screenshots/01-prazo.png)

_Prazo padrão de 30 dias e exceção de 15 dias para a Dra. Ana_

Vale a regra mais específica: profissional com especialidade, depois profissional, depois especialidade, e por fim o padrão da clínica. O número 0 significa sem limite.

# Retorno dentro do prazo

## 2. Localizar a consulta na agenda

![Consultas de 04/01 com presença lançada](scripts/screenshots/02-agenda.png)

_Consultas de 04/01 com presença lançada_

## 3. Abrir o menu da consulta e escolher "Agendar retorno"

![Menu da linha da consulta](scripts/screenshots/03-menu.png)

_Menu da linha da consulta_

## 4. Escolher o novo horário

A faixa amarela mostra o paciente, a consulta de origem e a data limite (19/01, 15 dias). A agenda passa a exibir somente os horários livres que servem para o retorno. Clique no botão + do horário desejado.

![Modo "Agendando retorno"](scripts/screenshots/04-faixa.png)

_Modo "Agendando retorno"_

## 5. Conferir o formulário e salvar

Paciente, especialidade, tipo Retorno e origem já vêm preenchidos. Para uma consulta feita antes de a clínica usar o sistema, use Informar manualmente.

![Formulário preenchido com a origem vinculada](scripts/screenshots/05-formulario.png)

_Formulário preenchido com a origem vinculada_

Como a consulta de origem está na mesma agenda, o sistema avisa que o paciente já tem um horário. É o esperado em um retorno: escolha Incluir mesmo assim.

![Aviso de agendamento já existente](scripts/screenshots/06-ja-existe.png)

_Aviso de agendamento já existente_

![Retorno da paciente Carla gravado em 11/01](scripts/screenshots/07-gravado.png)

_Retorno da paciente Carla gravado em 11/01_

# Retorno fora do prazo

## 6. O sistema avisa já no formulário

O paciente Diego consultou em 04/01 e o retorno foi pedido para 25/01: são 21 dias, acima dos 15.

![Aviso de prazo no formulário](scripts/screenshots/08-fora-do-prazo.png)

_Aviso de prazo no formulário_

## 7. Confirmar ou cancelar

Ao salvar (depois do aviso de horário já existente), o sistema pergunta se deseja marcar mesmo assim. O retorno não é bloqueado, e o usuário que confirmou fica registrado.

![Janela "Confirmar retorno"](scripts/screenshots/09-confirmar.png)

_Janela "Confirmar retorno"_

![Os dois retornos na agenda](scripts/screenshots/10-agenda-final.png)

_Os dois retornos na agenda_

> ⚠️ Queixa nova ou quadro diferente é uma nova consulta, não um retorno.

# Acompanhar os retornos

## 8. Relatório de retornos

Em Relatórios &gt; Retornos, na visão Detalhado, cada retorno mostra a origem, os dias passados, o prazo, a situação e quem confirmou. A chave Somente fora do prazo filtra as exceções. O botão Exportar gera a planilha.

![Relatório detalhado de janeiro/2027](scripts/screenshots/11-relatorio.png)

_Relatório detalhado de janeiro/2027_

## 9. Dashboard da agenda

No mês pesquisado, o quadro Particular x Convênio traz o total de retornos, presenças e faltas e quantos ficaram fora do prazo. Só entram retornos com presença ou falta já lançada. Clique em Retornos para abrir o relatório.

![Resumo dos retornos no dashboard (presenças simuladas)](scripts/screenshots/12-dashboard.png)

_Resumo dos retornos no dashboard (presenças simuladas)_
