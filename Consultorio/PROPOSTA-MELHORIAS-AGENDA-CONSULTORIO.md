# Agenda do consultório: revisão e proposta de melhorias

Revisão de 23/12/2026, só leitura: nada foi alterado no código. Base: o que vi nas telas ao gravar o manual (clínica de teste 7) e a leitura do front e da API.

Legenda: **[visto]** conferido na tela ou no código. **[a confirmar]** hipótese que precisa de teste antes de decidir.

## Como o modo consultório funciona hoje

- A clínica é do tipo Consultório quando `Clinica.IdClinicaTipo = 2`. O front decide tudo por `IsConsultorio()`; a API quase não diferencia (só "Pacientes do dia" e o validador de feriado).
- O modo é uma **máscara sobre a agenda de especialidades**: esconde as colunas S2 a S5, força "Sessão 1", renomeia "Presença" e esconde Entrada, Saída e Trocar Profissional. Por baixo continua a mesma agenda mensal, com os mesmos dados de sessão.
- O médico usa "Pacientes do dia" (`/atendimento/pacientesdia`), com Receber e selo Pago.

## O que ainda polui o processo do consultório

Itens que o consultório vê e não usa (todos **[visto]**):

| Onde | O que aparece | Por que atrapalha |
|---|---|---|
| Agenda, "Mais ações" | **Divergência Sessões** e **Fechar mês** | São conceitos de sessão. O Fechar mês marca como Ausente as sessões em branco; num consultório isso não faz sentido e assusta |
| Modal "Dados do agendamento" | Particular, Forma de Atendimento, Especialidade, Tipo Marcação, Método, Programa, Cooparticipativo | O consultório escolhe só profissional, horário, paciente e serviço. Os outros campos são obrigatórios e geram dúvida |
| Menu de opções da linha | **Adicionar mais** | **Correção da leitura do código:** coloca outro paciente no mesmo horário, ou seja, é o encaixe. Não é ruído; só o nome confunde. Na Fase 1 virou "Encaixar outro paciente" |
| Menu de opções da linha | **Horários Pac.** (quando a configuração está ligada) | PDF de horários semanais do paciente, próprio de terapia |
| Barra da agenda | Colunas Plano, Programa, Faixa etária, Guia | Convênio e programa estão fora do escopo do consultório |
| Início do mês | O consultório precisa **criar a agenda do mês** antes de agendar | É um passo de planejamento que um consultório não espera |
| Receber | A linha da sessão mostra "S1 – 01/12/2026" para uma consulta de 22/12 **[visto]** | Data e sessão confundem; a consulta é de um dia só |
| Avatar na tela | As iniciais ficam desatualizadas ao trocar de profissional **[visto]** | Detalhe visual |

## Propostas, em ordem de prioridade

Regra para todas: valem **só quando `IdClinicaTipo = 2`**. Clínica de especialidades não muda, o que dá o "sem quebrar nada".

### Fase 1: despoluir (baixo risco, só front)
1. Esconder Divergência Sessões e Fechar mês no consultório.
2. Renomear Adicionar mais para "Encaixar outro paciente" e esconder Horários Pac. no consultório.
3. No modal de agendamento, esconder o campo **Sessões** (o consultório marca um dia só; digitar 3 criaria três marcações). Forma de Atendimento, Particular, Especialidade e Tipo Marcação **ficam**: Forma distingue presencial e online, e Particular decide se aparece o Receber.
4. Colunas padrão do consultório sem Plano, Coop, Faixa etária, Guia, Programa, Método e Sessões, só para quem ainda não escolheu colunas (o usuário liga de volta em "Colunas").
5. **Investigado em 23/12, causa achada (correção pendente):** ao marcar a presença, o modal sugere como data a **1ª ocorrência do dia da semana no mês** (função `DataPadraoSessao`, `agendamento-sessoes.component.ts`), e não a data da própria consulta. A consulta de quarta 23/12 gravou `DataS1 = 02/12`. O Receber só mostra essa data gravada. O erro se espalha para Dashboard de Agenda, relatórios e competência da conta a receber. Correção proposta: no consultório, a data padrão da presença é a data da consulta.

### Fase 2: tirar o passo da agenda do mês
6. **Agenda do mês automática:** ao abrir "Agenda" no consultório, o sistema cria o mês atual e o próximo sozinho, copiando a agenda anterior. O botão Novo continua para casos especiais. **[a confirmar]** como a cópia (procedure `AgendaAbertura`, só no banco) trata meses de 4 e 5 semanas, pois a quantidade de sessões é copiada.
7. **Horários por modelo semanal:** o painel de horários já tem "Horários padrão" e formato Semanal. Oferecer no consultório um assistente curto: "Dr. Bruno atende seg, qua e sex, das 8h às 12h, de 30 em 30 min", que gera o mês e os seguintes.

### Fase 3: cenários do dia a dia
Cenários típicos de consultório e o que já existe ou falta:

| Cenário | Situação | Sugestão |
|---|---|---|
| Paciente falta | Existe o status Ausente **[visto]** | Atalho de um clique e relatório de faltas por paciente |
| Paciente cancela ou remarca | Existem Desmarcar e o campo "É remarcação?" **[visto]** | Ao desmarcar, oferecer "remarcar agora" e, se houver, "chamar quem está na fila de espera" |
| Fila de espera | CLI-000093 aguarda 4 decisões suas | Retomar já com o modo consultório como primeiro cliente |
| Retorno da consulta | Já existe (CLI-000103, prazo configurável) | Mostrar "retorno até dd/mm" no recibo e em Pacientes do dia |
| Encaixe | Existe (o antigo "Adicionar mais") **[visto no código]** | Já renomeado na Fase 1; falta só um aviso de horário já ocupado |
| Médico ausente, férias, feriado | Feriado da clínica existe (`ClinicaInatividadeDias`) | Bloqueio por profissional (férias, congresso), avisando os pacientes já marcados |
| Confirmação | Existe pelo WhatsApp **[visto]** | Ligada por padrão no consultório, com texto simples de consulta |
| Pagamento | Receber na recepção e no médico, com recibo | Receber antecipado (sinal) e cobrança de falta, **[a confirmar]** se faz sentido para o negócio |
| Valor da primeira consulta e do retorno | Depende de Tabela de Valores | Sugerir serviço "Consulta" e "Retorno" já cadastrados na criação da clínica |
| Fim do dia | Módulo de Caixa existe | Atalho "Fechar o caixa do dia" na tela Pacientes do dia |
| Prontuário e receituário | Existem, ligados ao atendimento | Abrir o prontuário direto da linha em Pacientes do dia |
| Primeiro acesso | Boas-vindas + Documentação (feito hoje) | Checklist "Cadastre profissional, serviço, horários" no consultório novo |

### Tudo interligado
O fluxo ideal que a proposta fecha: **agenda → presença → recebimento (caixa, conta a receber, recibo) → prontuário → retorno → relatório de produção**. Hoje cada elo existe, mas o médico e a recepção precisam saltar entre telas. Fase 3 ligaria esses elos a partir de "Pacientes do dia", que já é a tela central do médico.

## Como fazer sem quebrar nada
- Cada mudança fica atrás de `IsConsultorio()` (front) ou `IdClinicaTipo = 2` (API). Nenhuma tabela ou campo é removido.
- Testes: o front já tem `agendamento.component.spec.ts`; incluir casos com consultório ligado e desligado. Rodar os testes de integração da API numa cópia, como na rotina atual.
- Fase 2, item 6, mexe em procedure de banco: precisa script SQL, que **você roda em produção**.
- Fazer uma fase por vez, cada uma em branch numerada, com o manual revisado antes do merge.

## Manuais a revisar depois de cada fase
- **Fase 1:** capturar de novo os vídeos 2 e 3 (modal de agendamento e menu de opções mudam); revisar o guia e os 3 PDFs.
- **Fase 2:** reescrever o vídeo 1 ("Preparar a Agenda"), que hoje mostra Novo e Horários.
- **Fase 3:** um manual novo por recurso (fila de espera, bloqueio de profissional, fechamento do dia) e a atualização do guia `consultorio/`.
- Sempre: regerar o site (`gerar_site_docs.py`, `mkdocs gh-deploy`), atualizar o link do vídeo e conferir o link da Documentação no front.

## Decisões que preciso de você
1. Começo pela **Fase 1** (só front, sem risco)?
2. A agenda do mês deve ser **criada sozinha** no consultório (item 6)?
3. Quais cenários da Fase 3 são reais para seus clientes: encaixe, sinal antecipado, cobrança de falta, bloqueio por profissional?
