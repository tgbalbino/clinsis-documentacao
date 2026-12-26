# Manual Base do ClinSis

_O que é o sistema, o fluxo geral, os cadastros, a criação da agenda e as impressões_

Versão 2.0 — 26/12/2026

Este é o manual de entrada do ClinSis. Ele explica, em linguagem simples, o que o sistema faz, como as partes se encaixam (Cadastros → Agenda → Atendimento/Prontuário → Financeiro), quais cadastros precisam existir antes de agendar, como criar a agenda do mês, como configurar os horários e agendar pacientes, e para que serve cada impressão da agenda.

Assista ao vídeo narrado desta rotina: [https://youtu.be/YWRl6bxJVW4](https://youtu.be/YWRl6bxJVW4)

---

# 1. O que é o ClinSis

O ClinSis é um sistema web de gestão para clínicas de atendimento em saúde (fisioterapia, fonoaudiologia, psicologia, nutrição, terapia ocupacional e outras). Ele reúne, num só lugar, o que a clínica faz todos os dias: cadastrar pacientes e profissionais, montar a agenda mensal, registrar o atendimento e o prontuário, faturar convênios e controlar o dinheiro que entra e sai.

Funciona pelo navegador (computador, tablet ou celular), sem instalar nada. Cada clínica tem os seus próprios dados, e cada pessoa da equipe entra com o seu login e enxerga só o que o seu perfil permite.

![Tela inicial (Home) do administrador: atalhos para Agenda, Doc Faturamento, Prontuário, Caixa, Protocolo e Check-In. O menu lateral dá acesso a todos os módulos.](a01-home.png)

_Tela inicial (Home) do administrador: atalhos para Agenda, Doc Faturamento, Prontuário, Caixa, Protocolo e Check-In. O menu lateral dá acesso a todos os módulos._

## Objetivos do sistema

| Objetivo | Como o ClinSis ajuda |
|---|---|
| Organizar a agenda | Agenda mensal por profissional, com horários, pacientes vinculados e controle de presença sessão a sessão. |
| Centralizar o cadastro | Um só cadastro de pacientes, profissionais, convênios (operadoras) e usuários, sem planilhas paralelas. |
| Registrar o atendimento | Prontuário do paciente feito pelo profissional, com modelos (tipos e alíneas) definidos pela clínica. |
| Controlar o financeiro | Contas a Receber (pacientes e convênios), Contas a Pagar (profissionais e despesas), Caixa, Fluxo de Caixa e Dashboard. |
| Dar visibilidade | Relatórios e dashboards de agenda, presença, produção e faturamento para a gestão decidir com números. |
| Controlar quem faz o quê | Perfis de acesso (Administrador, Atendente, Profissional), setores e permissões extras por usuário. |

Ao abrir a Home, o administrador pode ver o aviso Profissionais sem agenda: "Existem N profissional(is) ativo(s) sem agenda nas últimas 2 agendas. Deseja visualizar a tela de inativação de profissionais?". Sim, visualizar abre a lista de profissionais para inativar quem não atende mais; Não fecha o aviso; e Adiar aviso o esconde pelo tempo escolhido (por exemplo, 1 hora).

![Home com o aviso de profissionais ativos sem agenda nas últimas agendas, com as opções Sim, Não e Adiar aviso.](a01b-home-aviso-sem-agenda.png)

_Home com o aviso de profissionais ativos sem agenda nas últimas agendas, com as opções Sim, Não e Adiar aviso._

## Funcionalidades base (menu lateral)

| Menu | Para que serve |
|---|---|
| Cadastros | Acessos, Clínica, Setores, Medicação, Exame, Pacientes, Profissionais, Operadoras, Fornecedor, Pessoa e Aniversariantes. |
| Agenda | Criar a agenda do mês, definir os horários dos profissionais e agendar pacientes. |
| Dashboard Agenda | Painel gerencial com cartões, gráficos e tabelas da agenda (ocupação, presença, faturamento por convênio). |
| Atendimento | Lista dos atendimentos realizados pelos profissionais. |
| Prontuário | Prontuários do profissional e, no botão Por paciente, o histórico de um paciente. |
| Contrato | Contratos de atendimento com pacientes, inclusive com assinatura eletrônica (D4Sign). |
| Doc. Faturamento | Guias/documentos de faturamento de convênios e relatório de faturamento. |
| Caixa | Abertura e fechamento de caixa, solicitações de cancelamento e histórico. |
| Protocolo | Protocolos de atendimento (módulo opcional da clínica). |
| Configurações | Página única, com busca, só para o administrador: Horários, Especialidade, Feriados, Formas de Pagamento, Tabelas de Valores, Parâmetros, Layout de Contrato, Tipos e Alíneas do Prontuário, Plano de Contas, Centro de Custos e Contas Financeiras, entre outras. |
| Relatórios | Relatórios de Cobrança, Paciente, Agenda, Prontuário, Pagamentos e Contratos. |
| Financeiro | Contas a Pagar, Contas a Receber, Movimentos Financeiros, Cheques, Conciliação OFX, Dashboard e Fluxo de Caixa. |

![Configurações: todas as telas de configuração em grupos, com busca no alto (só para o administrador).](a02-configuracoes.png)

_Configurações: todas as telas de configuração em grupos, com busca no alto (só para o administrador)._

## Se você usava o menu antigo

Nenhuma tela foi removida. Alguns itens mudaram de lugar:

| Antes | Agora |
|---|---|
| Tabelas Aux. | Configurações |
| Prontuário → Tipos e Alíneas | Configurações, grupo Atendimento e prontuário |
| Financeiro → Cadastros | Configurações, grupo Financeiro |
| Paciente → Entrada, Saída, Inativação e Revisão cadastral | Botões no alto de Cadastros → Pacientes |
| Profissional → Inativação | Botão no alto de Cadastros → Profissionais |
| Categ. Fornecedor | Botão Categorias em Cadastros → Fornecedor |
| Prontuário → Pacientes | Botão Por paciente na tela Prontuário |
| Protocolo → Novo e Relatório | Botões no alto da tela Protocolo |

> ⚠️ Alguns módulos (Contrato, Doc. Faturamento, Caixa, Protocolo, Check-In) são opcionais e só aparecem para clínicas que os contrataram/ativaram.

## Perfis de acesso

Cada usuário tem um perfil principal e, se necessário, um perfil secundário:

| Perfil | O que faz |
|---|---|
| Administrador | Acesso total: cadastros, configurações, acessos, agenda, financeiro e relatórios. |
| Atendente | Rotina da recepção: cadastros de pacientes, agenda e agendamentos, guias/faturamento e caixa. |
| Profissional | Vê a própria agenda e pacientes do dia, registra sessões e faz os prontuários. |

> ⚠️ Regra do sistema: um usuário não pode ter Administrador + Atendente ao mesmo tempo. Combinações com Profissional (ex.: Atendente + Profissional) são permitidas.

# 2. Fluxo geral do sistema

Tudo no ClinSis segue uma ordem natural. Cada etapa depende da anterior:

![Fluxo geral: Cadastros → Agenda → Atendimento e Prontuário → Financeiro.](h01-fluxo.png)

_Fluxo geral: Cadastros → Agenda → Atendimento e Prontuário → Financeiro._

| Etapa | O que acontece | Onde fazer |
|---|---|---|
| 1. Cadastros | Cadastra-se a clínica, os setores, as especialidades, os profissionais, os pacientes, os convênios e os acessos (logins) da equipe. | Menus Cadastros e Configurações |
| 2. Agenda | Cria-se a agenda do mês, definem-se os horários de cada profissional e vinculam-se os pacientes aos horários. | Menu Agenda |
| 3. Atendimento e Prontuário | A cada sessão marca-se presença ou ausência; o profissional registra o prontuário do paciente. | Agenda (sessões), menus Atendimento e Prontuário |
| 4. Contas a Receber | O atendimento gera cobrança: pelo Check-in (particular), pela Cobrança de Paciente ou pelo faturamento de convênio. Cada cobrança vira uma Conta a Receber, que é baixada quando o pagamento entra. | Financeiro → Contas a Receber |
| 4. Contas a Pagar | O que a clínica deve pagar — despesas, fornecedores e o pagamento dos profissionais calculado a partir das sessões realizadas — vira Conta a Pagar, baixada quando é paga. | Financeiro → Contas a Pagar |

![Contas a Receber: cartões de resumo (Em Aberto, Vencido, Vence Hoje, A Vencer, Recebido no Mês) e a lista de cobranças. Contas a Pagar segue o mesmo modelo.](f05-contas-receber.png)

_Contas a Receber: cartões de resumo (Em Aberto, Vencido, Vence Hoje, A Vencer, Recebido no Mês) e a lista de cobranças. Contas a Pagar segue o mesmo modelo._

![Prontuário: o profissional (ou o administrador) filtra e abre os prontuários por tipo, profissional, paciente e período.](f03-prontuario.png)

_Prontuário: o profissional (ou o administrador) filtra e abre os prontuários por tipo, profissional, paciente e período._

Cada uma dessas rotinas financeiras e clínicas tem manual próprio nesta mesma biblioteca de documentação (Contas a Receber, Contas a Pagar, Checkin, Pagamento de Profissionais, Módulo de Caixa e outros). Este manual foca na base: Cadastros → Agenda.

# 3. Cadastros principais para a agenda

Antes de criar qualquer agenda, é preciso que estes cadastros existam. A ordem abaixo evita retrabalho, pois um depende do outro:

| Ordem | Cadastro | Menu | Por que é necessário |
|---|---|---|---|
| 1 | Clínica | Cadastros → Clínica | Dados da clínica (endereço, contato, responsável) e contadores de pacientes, profissionais e acessos. |
| 2 | Setores | Cadastros → Setores | Áreas da equipe (ex.: Recepção, Contabilidade). Usado ao criar o acesso de cada usuário. |
| 3 | Especialidades | Configurações → Especialidade | Tipos de atendimento (Fisioterapia, Psicologia…). Cada agendamento tem uma especialidade. |
| 4 | Operadoras (convênios) | Cadastros → Operadoras | Convênios/planos atendidos. Um atendimento é Particular ou vinculado a um plano. |
| 5 | Profissionais | Cadastros → Profissionais | Quem atende. Só profissionais cadastrados podem ter horários na agenda. |
| 6 | Pacientes | Cadastros → Pacientes | Quem é atendido. Só pacientes cadastrados podem ser vinculados a um horário. |
| 7 | Horários | Configurações → Horários | Lista de horários que a clínica trabalha (07:00, 07:30…). Base para os horários de cada profissional. |
| 8 | Acessos | Cadastros → Acessos | Logins da equipe (Atendente, Profissional), com perfil e setor. |

## Clínica

Mostra os totais da clínica — pacientes, profissionais e acessos, ativos e inativos — e permite editar endereço, contato e o responsável (usado na geração de contratos). Também há o atalho Gerenciar imagens da clínica.

![Cadastros → Clínica: cartões com totais de Pacientes, Profissionais e Acessos (ativos/inativos).](c01b-clinica-topo.png)

_Cadastros → Clínica: cartões com totais de Pacientes, Profissionais e Acessos (ativos/inativos)._

## Setores

Lista simples de setores (Financeiro, Contabilidade, Recepção…). Um setor pode ser ativado ou desativado. Ele é escolhido ao dar acesso a um usuário.

![Cadastros → Setores: nome e situação (ativo/inativo) de cada setor.](c02-setores.png)

_Cadastros → Setores: nome e situação (ativo/inativo) de cada setor._

## Especialidades

Define os tipos de atendimento da clínica. Cada especialidade tem descrição, abreviação (que aparece na agenda, ex.: FONO), Tipo de Cobrança (Por Sessão ou Paciente) e Relatório Compartilhado (Prontuários), que controla se um profissional enxerga o prontuário finalizado de um colega. Os detalhes estão no manual "Cadastro de Especialidades".

![Configurações → Especialidade: descrição, abreviação, tipo de cobrança, compartilhamento de relatório e situação.](c03-especialidades.png)

_Configurações → Especialidade: descrição, abreviação, tipo de cobrança, compartilhamento de relatório e situação._

## Profissionais

O cadastro do profissional reúne CPF, nome, data de nascimento, Locação, Nome Agenda (o nome curto que aparece na grade da agenda), registro profissional (conselho), endereço, contatos e se é estagiário. Os campos marcados com * são obrigatórios. O profissional pode ser ativado ou inativado, um a um no cadastro ou em massa pelo botão Inativação, no alto da lista de profissionais.

Em Cadastros → Profissionais ficam todos os profissionais. No alto, o botão Novo abre o cadastro, e a pesquisa por nome ou CPF tem três filtros: Estágio (Ambos, Só Profissionais ou Só Estagiários), Especialidade e Ativo (Ativo, Inativo ou Ambos, para ver ativos e inativos juntos). A primeira coluna mostra um visto verde para o profissional ativo e um X vermelho para o inativo, e a linha do inativo aparece em vermelho. Na coluna Acesso, o ícone verde com visto indica que o profissional já tem login; o ícone azul com sinal de mais (Liberar Acesso) permite criar o acesso dele com um clique.

![Cadastros → Profissionais, com o filtro Ativo em Ambos: inativos em vermelho, coluna Acesso e botão Novo no alto.](c04-profissional-lista.png)

_Cadastros → Profissionais, com o filtro Ativo em Ambos: inativos em vermelho, coluna Acesso e botão Novo no alto._

![Cadastros → Profissionais → Novo: dados pessoais, endereço e contato. O botão Novo fica no cabeçalho da tela.](c05-profissional-cadastro.png)

_Cadastros → Profissionais → Novo: dados pessoais, endereço e contato. O botão Novo fica no cabeçalho da tela._

> ⚠️ O profissional e o usuário de acesso dele são ligados pelo CPF. Se o nome ou a data de nascimento for alterado no cadastro do profissional (ou da pessoa), o nome do usuário de acesso é atualizado junto; e se o próprio usuário alterar o nome ou a data de nascimento em Perfil, o cadastro do profissional também é atualizado.

## Pacientes

O cadastro do paciente pede CPF, titular, nome, data de nascimento, sexo, mãe, pai, estado civil, endereço e celular (campos com *), além de dados opcionais como RG, CPS (carteira do convênio), indicação médica, doença/alergia e responsável, com anexo de laudo. Depois de cadastrado, o paciente pode ser vinculado a horários da agenda. No alto da lista de pacientes ficam os botões Entrada e Saída (registro do tipo, data e motivo da entrada ou saída do paciente no tratamento) e Inativação.

O botão Novo fica no cabeçalho da tela de cadastro (Paciente, Profissional, Operadora e Serviço). Na aba Dados principais, o campo Celular para WhatsApp e a autorização de recebimento ficam logo abaixo dos telefones (veja o manual do WhatsApp). Quando a data de nascimento indica um paciente menor de 15 anos, o Estado Civil vazio é preenchido com Solteiro.

![Cadastros → Pacientes: lista com os botões Entrada, Saída, Inativação e Revisão cadastral no alto.](c06-paciente-lista.png)

_Cadastros → Pacientes: lista com os botões Entrada, Saída, Inativação e Revisão cadastral no alto._

![Cadastros → Pacientes → Novo: dados pessoais, endereço, outras informações (incluindo o Celular para WhatsApp), responsável e laudo.](c07-paciente-cadastro.png)

_Cadastros → Pacientes → Novo: dados pessoais, endereço, outras informações (incluindo o Celular para WhatsApp), responsável e laudo._

## Operadoras (convênios)

Cadastro dos convênios/planos atendidos pela clínica. No agendamento, o paciente atendido por convênio (Atendimento Particular = Não) é vinculado a uma operadora; o atendimento "PROPRIO" representa o particular. A lista tem o botão Novo e, em cada operadora, o link Pacientes.

![Cadastros → Operadoras: convênios cadastrados.](c08-operadoras.png)

_Cadastros → Operadoras: convênios cadastrados._

Em Cadastros → Operadoras, o link Pacientes abre os pacientes da operadora própria. Para cada paciente há Gerar Cartão, Renovar Plano e, quando o paciente ainda não tem validade do plano, Gerar Plano (Contrato), que abre o mesmo fluxo da renovação para criar o contrato do plano.

![Pacientes da operadora: lista da operadora com os botões de cartão e de plano.](c08c-operadora-pacientes.png)

_Pacientes da operadora: lista da operadora com os botões de cartão e de plano._

# 4. Cadastro de Acesso (usuários do sistema)

O acesso é o login de quem usa o sistema. Fica em Cadastros → Acessos e só é visível para o Administrador. A lista mostra, para cada usuário: se está ativo, nome, e-mail, data de cadastro, perfil, perfil secundário, setor e se controla caixa.

![Cadastros → Acessos: lista de usuários da clínica (e-mails ocultados neste manual).](c08b-acessos-lista.png)

_Cadastros → Acessos: lista de usuários da clínica (e-mails ocultados neste manual)._

O botão Filtros permite localizar usuários por Status (ativos/inativos), nome, Perfil, Perfil secundário e Setor. O Log de acessos registra cada entrada; acessos suspeitos (vários pontos de risco, como outro país ou aparelho novo) aparecem em vermelho com o selo "Acesso suspeito/grave", e ao clicar na linha se vê o detalhe (IP, região e aparelho).

![Filtros da lista de Acessos: status, nome, perfil, perfil secundário e setor.](c08d-acessos-filtros.png)

_Filtros da lista de Acessos: status, nome, perfil, perfil secundário e setor._

> ⚠️ No primeiro acesso de um usuário, o sistema mostra uma mensagem de boas-vindas curta e uma apresentação guiada que destaca o menu Documentação. Quem ainda não tem data de nascimento cadastrada recebe, ao entrar, um aviso para preencher e salvar (é opcional: "Agora não" adia por 1 dia).

## Criando um novo acesso

Clique em Novo. O formulário Novo acesso à clínica é único, tanto para quem já tem usuário quanto para quem ainda não tem. Comece pelo CPF e clique na lupa: o sistema carrega ou completa os dados do usuário.

![Novo acesso à clínica: CPF com busca, e-mail, nome, data de nascimento, perfil, perfil secundário, setor e Controla Caixa.](c09b-acesso-novo.png)

_Novo acesso à clínica: CPF com busca, e-mail, nome, data de nascimento, perfil, perfil secundário, setor e Controla Caixa._

| Campo | Como preencher |
|---|---|
| CPF (obrigatório) | Informe e clique na lupa. Se a pessoa já tem usuário, os dados vêm preenchidos e o login existente passa a valer também para esta clínica. Se o login já existir em outro cadastro, o sistema avisa que o login está duplicado. |
| E-mail, Nome e Data de nascimento (obrigatórios) | Dados do usuário. O e-mail é usado para os avisos do sistema, e a data de nascimento ajuda a confirmar a identidade. |
| Perfil (obrigatório) | Recepção, Profissional ou Administrador. Define o que a pessoa enxerga no menu. |
| Perfil secundário | Opcional: um segundo perfil para quem exerce dois papéis. A pessoa alterna entre eles em Alterar Perfil, na Home. |
| Setor | Setor da clínica a que a pessoa pertence (por exemplo, Recepção, Contabilidade). Em N/I o usuário fica sem setor. |
| Controla Caixa (exige caixa aberto) | Quando ligada, o usuário só consegue lançar baixas com o caixa aberto. |

> ⚠️ Ao salvar, o usuário novo recebe a senha padrão do sistema e deve trocá-la. Usuários de perfil Profissional também podem ter o acesso liberado direto na lista de profissionais, pelo ícone azul da coluna Acesso.

## Gerenciando um acesso existente

Na coluna de ações (botão de engrenagem) de cada usuário há:

![Menu de ações do usuário: Editar, Desativar, Permissões, bloquear dias e Resetar para senha padrão.](c10-acesso-menu.png)

_Menu de ações do usuário: Editar, Desativar, Permissões, bloquear dias e Resetar para senha padrão._

| Opção | Para que serve |
|---|---|
| Editar | Altera Perfil, Perfil Secundário, Setor e liga/desliga Controla Caixa (exige caixa aberto para o usuário lançar baixas). O CPF aparece mascarado. |
| Desativar / Ativar | Bloqueia ou libera o acesso do usuário à clínica, sem apagar o histórico. |
| Permissões | Permissões extras por usuário. Hoje existe "Permite gerenciar acessos", que libera a tela de Acessos para quem não é administrador. |
| bloquear dias | Define em quais dias da semana o usuário pode entrar (marque só os dias permitidos). |
| Resetar para senha padrão | Devolve a senha ao padrão do sistema, útil quando o usuário esquece a própria. |
| Log de acessos (botão no topo) | Histórico de quando cada usuário entrou no sistema. |

![Editar: perfil, perfil secundário, setor e a chave "Controla Caixa".](c11-acesso-editar.png)

_Editar: perfil, perfil secundário, setor e a chave "Controla Caixa"._

![Permissões do usuário: adicionar permissões extras.](c12-acesso-permissoes.png)

_Permissões do usuário: adicionar permissões extras._

![Bloqueio de dias: marque os dias da semana em que o usuário pode acessar.](c13-acesso-bloqueio-dias.png)

_Bloqueio de dias: marque os dias da semana em que o usuário pode acessar._

# 5. Criação da agenda

A agenda do ClinSis é mensal: existe uma agenda para cada mês/ano. Ela fica em Agenda no menu. A lista mostra todas as agendas criadas, da mais recente para a mais antiga, e cada uma tem os botões abaixo.

Em cada linha, o botão azul Acessar abre a agenda do mês e o menu Mais ações reúne Relatório, Horários e Divergência Sessões. A agenda do mês atual tem o selo Atual e a linha destacada em azul claro.

![Menu Agenda: lista de agendas por Ano/Mês, com Acessar em destaque, o menu Mais ações e o mês atual marcado.](b00-agenda-lista.png)

_Menu Agenda: lista de agendas por Ano/Mês, com Acessar em destaque, o menu Mais ações e o mês atual marcado._

![Mais ações: Relatório, Horários e Divergência Sessões.](b00b-agenda-mais-acoes.png)

_Mais ações: Relatório, Horários e Divergência Sessões._

| Botão | Função |
|---|---|
| Relatório | Resumo do mês: quantidade de agendamentos, pacientes, sessões, presentes, ausentes e desmarcações. |
| Horários | Define os horários de cada profissional naquele mês (antes o botão se chamava "Prof. horários"). |
| Acessar | Abre a grade de agendamento, onde os pacientes são vinculados e as sessões marcadas (antes "Ver Agenda"). |
| Divergência Sessões | Lista os agendamentos cuja quantidade de Sessões difere das Sessões Esperadas do mês (quantas vezes o dia da semana acontece) e permite Ajustar, um a um ou em lote. O botão Ajustar Seleção fica numa barra no topo da lista, junto com o total de divergências e de selecionadas, e acompanha a rolagem. |
| Lixeira (vermelho) | Remove a agenda do mês. |
| Remoção Rápida de Pacientes (link no topo) | Atalho para remover pacientes da agenda em lote. |

## Passo a passo: criar a agenda do mês

1. Clique em Novo. 2. Escolha o Mês e o Ano. 3. Se quiser aproveitar o mês anterior, marque Copiar agenda anterior e escolha qual agenda será clonada. 4. Clique em Salvar.

![Nova Agenda: mês, ano e a opção de copiar uma agenda anterior.](b01-nova-agenda.png)

_Nova Agenda: mês, ano e a opção de copiar uma agenda anterior._

> ⚠️ Se a agenda escolhida não for a do mês corrente, o sistema pede uma confirmação extra. E só pode existir uma agenda por mês/ano: tentar criar de novo mostra a mensagem "Já existe uma agenda criada para (mês/ano)".

## Criar do zero ou copiar a anterior?

| Opção | O que acontece |
|---|---|
| Sem copiar | A agenda nasce vazia: é preciso definir os horários dos profissionais e vincular os pacientes. |
| Copiar agenda anterior | O sistema copia para o novo mês os horários dos profissionais e os pacientes já vinculados a eles. Os status das sessões (presente/ausente…) e as datas das sessões são zerados, pois o mês novo ainda não aconteceu. |

> ⚠️ Copiar a agenda anterior é o caminho mais rápido na rotina: os pacientes fixos continuam nos mesmos dias e horários, e você só ajusta as exceções.

# 6. Parametrização de horários

Há dois níveis de horários, e é importante não confundir:

| Nível | Onde | O que define |
|---|---|---|
| Horários da clínica | Configurações → Horários | A lista geral de horários que a clínica trabalha (ex.: 07:00, 07:30, 08:00…). É o "cardápio" de horários. |
| Horários do profissional | Agenda → Horários | Quais desses horários cada profissional atende, em cada dia da semana (ou em datas específicas), naquele mês. |

## Horários da clínica (Configurações → Horários)

Cada horário tem uma Situação (Ativo/Inativo) e um botão para ativar ou desativar. Só horários ativos aparecem na hora de montar a agenda do profissional. Há duas formas de cadastrar:

![Configuração de Horários: lista com situação, botão Ativar/Desativar, campo para novo horário e "Gerar Horários".](b02-horarios.png)

_Configuração de Horários: lista com situação, botão Ativar/Desativar, campo para novo horário e "Gerar Horários"._

| Forma | Como usar |
|---|---|
| Novo (um a um) | Digite o horário no formato 00:00 (ex.: 08:30) e clique em Novo. |
| Gerar Horários (em lote) | Informe Horário Início, Horário Fim e o Intervalo (de 5 em 5 até de 50 em 50 minutos). O sistema cria todos os horários do período. |

![Gerar Horários: exemplo de 08:00 às 18:00 de 30 em 30 minutos.](b03-gerar-horarios.png)

_Gerar Horários: exemplo de 08:00 às 18:00 de 30 em 30 minutos._

## Horários do profissional (Agenda → Horários)

Depois de criada a agenda do mês, clique em Horários nela. A tela "Profissional Agenda" monta a grade de cada profissional. No primeiro acesso, uma apresentação rápida mostra o que mudou no layout e onde voltar ao layout anterior.

![Primeiro acesso: apresentação do novo layout da tela de horários.](b04-prof-horarios-apresentacao.png)

_Primeiro acesso: apresentação do novo layout da tela de horários._

1. Escolha o Profissional na lista (ou use Buscar para procurar por nome, CPF ou código). Ao lado aparecem quantos horários ele já tem, em quantos dias da semana e em quantas datas específicas. 2. Escolha Semanal (dia da semana que se repete o mês inteiro) ou Data específica (um dia do mês). Se a clínica trabalha com um só formato, essa escolha não aparece. 3. No Semanal, marque um ou vários dias da semana: os mesmos horários serão incluídos em todos. O número embaixo de cada dia é quantos horários ele já tem. 4. Marque os horários, que ficam separados em Madrugada, Manhã, Tarde e Noite, cada período com "marcar período" e "limpar". Horários que o dia já tem aparecem tracejados e não são incluídos de novo. 5. Clique no botão de incluir, que diz quantos horários e em quais dias serão incluídos (ex.: "Incluir 25 horários em Seg, Qua").

![Horários: Seg e Qua marcados, período da Manhã selecionado e, à direita, a grade da semana com os horários já cadastrados.](b05-prof-horarios-selecionado.png)

_Horários: Seg e Qua marcados, período da Manhã selecionado e, à direita, a grade da semana com os horários já cadastrados._

À direita, Horários cadastrados mostra a grade da semana (uma coluna por dia) e, na outra aba, as datas específicas. Para remover, clique nos horários (ficam riscados em vermelho) ou use "marcar dia"; uma barra mostra quantos estão marcados e o botão Remover, que pede confirmação.

| Recurso | Para que serve |
|---|---|
| Manter marcação após incluir | Mantém os horários marcados depois de incluir, para repetir a mesma seleção em outro dia sem remarcar tudo. |
| Mais ações → Transferir horários para outro profissional | Passa a agenda deste profissional (horários e pacientes) para outro. Útil quando um profissional sai. |
| Mais ações → Clonar horários para outro profissional | Copia os horários deste profissional para outro, sem tirar do original. |
| Mais ações → Remover todos os horários deste profissional | Marca todos os horários do profissional no mês para remoção e pede confirmação. |
| Novo layout / Layout anterior (topo da tela) | Troca entre o layout novo e o anterior. A tela abre sempre no último layout escolhido pelo usuário, e o rodapé lembra onde fica essa troca. |

![Menu Mais ações: transferir, clonar ou remover todos os horários do profissional.](b06-prof-horarios-mais-acoes.png)

_Menu Mais ações: transferir, clonar ou remover todos os horários do profissional._

> ⚠️ Sem horários de profissional definidos, a grade de agendamento fica vazia: não há onde vincular pacientes.

# 7. Agendamento de pacientes

Com a agenda criada e os horários dos profissionais definidos, o agendamento é feito em Agenda → Acessar (ou pelo botão Agendamento dentro de Horários). A tela é uma grade: cada linha é um horário de um profissional em um dia da semana ou data.

![Grade de agendamento: horários dos profissionais, pacientes vinculados, plano, sessões e status de cada sessão.](d01-agendamento.png)

_Grade de agendamento: horários dos profissionais, pacientes vinculados, plano, sessões e status de cada sessão._

As linhas em branco com o botão verde (+) são horários vagos. As linhas com o botão azul de engrenagem já têm paciente. A cor da linha pode indicar a situação da guia de faturamento. Use "Somente vagos" para listar apenas os horários livres.

## Como agendar um paciente

1. Na linha vaga, clique no botão verde (+). 2. Em "Vincular Paciente" pesquise pelo nome e selecione o paciente. 3. Preencha o formulário e clique em Salvar.

![Vincular Paciente: busca do paciente cadastrado (nome, data de nascimento, mãe, pai e município).](d04-vincular-busca.png)

_Vincular Paciente: busca do paciente cadastrado (nome, data de nascimento, mãe, pai e município)._

![Formulário do agendamento preenchido: dados do horário, do paciente e as informações do atendimento.](d06-agendar-form-preenchido.png)

_Formulário do agendamento preenchido: dados do horário, do paciente e as informações do atendimento._

| Campo | O que informar |
|---|---|
| Atendimento Particular? * | Sim = paciente particular. Não = atendido por convênio; nesse caso aparecem também Plano (operadora), Cooparticipativo e Nº Doc Faturamento (guia). |
| Sessões * | Quantas sessões o paciente tem naquele horário no mês (a agenda tem até 5 colunas de sessão: Sessão 1 a Sessão 5, uma por ocorrência do dia da semana no mês). |
| Forma Atendimento * | Presencial ou Online. |
| Especialidade * | A especialidade do atendimento (ex.: FONO, PSICO). |
| Tipo Marcação * | NI (não informado), Avaliação ou Consulta/Sessão. |
| Método * e Programa * | Método terapêutico e programa/agrupamento definidos nas tabelas auxiliares da clínica. |
| Data Entrada | Data em que o paciente começou nesse horário. |
| Observação | Texto livre. Uma linha com observação mostra um ícone de comentário para leitura rápida. |

> ⚠️ Os campos marcados com * são obrigatórios. Para vincular mais de um paciente ao mesmo horário (por exemplo, atendimento em grupo), use Adicionar mais na linha.

## Ações sobre um agendamento existente

O botão de engrenagem de cada linha abre o menu de ações:

![Menu de ações da linha: Editar, Sessão, Adicionar mais, Desmarcar, Entrada, Saída, Trocar Profissional e Horários Pac.](d02-agendamento-menu-linha.png)

_Menu de ações da linha: Editar, Sessão, Adicionar mais, Desmarcar, Entrada, Saída, Trocar Profissional e Horários Pac._

| Ação | Para que serve |
|---|---|
| Editar | Corrige os dados do agendamento (sessões, plano, especialidade, observação…). |
| Sessão | Marca o resultado de uma sessão (ex.: Presente, Ausente) no dia em que ela acontece. Abre a janela "Marcar Sessão" para escolher qual sessão (1 a 5). |
| Adicionar mais | Vincula outro paciente ao mesmo horário do profissional. |
| Desmarcar | Remove o paciente daquele horário (pede confirmação antes). |
| Entrada / Saída | Registra a entrada ou a saída do paciente no tratamento (tipo, data e motivo). |
| Trocar Profissional | Passa o paciente para outro profissional. |
| Horários Pac. | Gera o PDF com todos os horários do paciente no mês (veja a seção de impressões). |

![Marcar Sessão: identifica profissional, paciente, dia e hora e pede a sessão a marcar.](d07-sessao.png)

_Marcar Sessão: identifica profissional, paciente, dia e hora e pede a sessão a marcar._

> ⚠️ Também é possível marcar a sessão com duplo clique na célula da coluna Sessão 1…5 da linha do paciente.

## Novidades de outubro de 2026

| Novidade | Como funciona |
|---|---|
| Versão no login | O rodapé da tela de login mostra a versão do front e a versão da API, separadas por "-" (por exemplo, 2.2.46-2.2.34), útil para o suporte. |
| Página Sobre o ClinSis | Página pública, sem login, no endereço /sobre, com formulário de contato (e-mail e Telegram) para pedir demonstração. |
| Tema claro, escuro e azul | Cada usuário escolhe o tema, e a preferência fica salva no usuário. O seletor também existe no login e na página Sobre. |
| Datas comemorativas | Em datas como Outubro Rosa, Novembro Azul, Natal e Páscoa, a logo ganha um texto explicando a data (passe o mouse) e a Home mostra uma faixa temática. Não atrapalha o trabalho. |
| Botão Novo no cabeçalho | Nos cadastros de Paciente, Profissional, Operadora e Serviço, o botão Novo subiu para o cabeçalho da tela, ao lado do título, no canto direito. |
| Filtros da lista de Profissional | Os filtros Ativo e Estágio ganharam a opção Ambos. |
| WhatsApp no cadastro do paciente | A autorização de WhatsApp passou para a aba Dados principais, logo abaixo dos telefones, e o sistema valida os números usados no WhatsApp. |
| Agenda do profissional (consultório) | Para consultório de um profissional com agenda por data: calendário do mês com marcação por dia, horários por dia, prévia antes de gravar e bloqueio de feriados e recessos da Inatividade da clínica. |
| Aviso de paciente já agendado | Ao marcar, o sistema avisa quando o paciente já tem agendamento na agenda, e a pesquisa da agenda ignora acentos. |
| Responsáveis, Revisão cadastral, Totem e Painel | Têm manuais próprios: Responsáveis do Paciente, Revisão Cadastral de Pacientes, Totem de Check-in e Painel de Chegada (TV). |

## Novidades de novembro e dezembro de 2026

| Novidade | Como funciona |
|---|---|
| Segurança do login | O administrador pode proteger o login com um segundo fator: código do aplicativo autenticador (MFA/TOTP, com a opção de confiar no aparelho) ou aviso pelo Telegram no login da Área do Administrador. Também é possível entrar direto com a biometria ou chave de segurança do aparelho (WebAuthn). A configuração é feita pela equipe do ClinSis. |
| Termos e Consentimentos | Menu próprio e modelos em Configurações → Modelos de Termos: a clínica cria termos, emite para pacientes e consulta o que foi assinado. O módulo é liberado por clínica. |
| Atualização automática do sistema | O sistema percebe quando há uma versão nova do front, ao abrir, no login e com a aba aberta, e atualiza para você não ficar com tela antiga. O painel de versões mostra o que está em cada aparelho. |
| Cadastro do paciente | Validação de pacientes homônimos no cadastro, calendário na data de nascimento, aba Planos / Cobrança com os planos vinculados ao paciente, e o indicador Ativo na lista de pacientes. |
| Agenda: feriados e remoção de marcação | A agenda avisa feriados pendentes do mês. O administrador pode remover a marcação de uma sessão (presença, ausência ou justificada), com motivo obrigatório escolhido em Motivos, e o sistema guarda o registro do que havia antes. |
| Divergências de sessão e Fechar mês | Tela para ajustar agendamentos com número de sessões diferente do mês e para fechar o mês marcando as sessões vazias como Ausente (com prévia, histórico e desfazer). Têm manual próprio. |
| Logos da clínica | Em Clínica, a área Imagens (Gerenciar) guarda os logotipos usados nos relatórios, nas confirmações e na tela do sistema. |
| Mais manuais | Marketing e mensagem para ausentes no WhatsApp, Dashboard de Agenda com competência mensal e Efetividade do aviso têm manuais próprios. |

## Ferramentas da tela de agendamento

| Botão | Função |
|---|---|
| Filtros | Filtra a grade por data, paciente, dias, profissionais, quantidade de sessões, método, cooparticipativo, particular e pelo status de cada sessão. |
| Relatórios | Abre a janela das impressões do dia (veja a seção 8). |
| Exportar | Abre a janela "Exportar agenda (CSV)" com duas opções em seleção: Com os filtros aplicados (o que está na tela, considerando filtros e pesquisa rápida, de todas as páginas) ou Agenda inteira (todos os horários, sem filtro). Cada opção mostra a quantidade de registros; o botão Exportar fica no rodapé da janela. |
| Pesquisa rápida | Encontra rapidamente um profissional ou paciente na agenda. |
| Colunas | Escolhe quais colunas ficam visíveis na grade; a escolha fica salva para o usuário. Também traz a opção Mostrar nomes longos completos, em mais de uma linha: desmarcada (padrão), Paciente, Profissional, Plano e Programa ficam em uma linha só, com "..." no fim quando o nome é longo, e o nome inteiro aparece ao passar o mouse (no celular, na seta ao lado da hora). |
| Enviar lembretes | Abre a página "WhatsApp - Enviar lembretes", com os pacientes que têm horário na data escolhida (veja abaixo). Antes se chamava "WhatsApp do dia". |
| Somente vagos | Mostra só os horários sem paciente. |
| Anterior / Próxima agenda | Setas para navegar entre os meses. |

## Enviar lembretes: envio manual pela agenda

O botão Enviar lembretes abre a página WhatsApp - Enviar lembretes. Ela lista, uma linha por paciente, quem tem agendamento na data escolhida (setas trocam o dia, "Hoje" volta para hoje e o campo Paciente filtra pelo nome), com o celular e os horários e profissionais do paciente naquele dia. O botão verde Enviar abre o WhatsApp no navegador já com a mensagem pronta; o envio é feito por você, o sistema não manda nada sozinho. Paciente com mais de um agendamento no dia recebe uma única mensagem. O envio só é liberado para hoje e para amanhã; nas outras datas a tela serve só para consulta.

![WhatsApp - Enviar lembretes: pacientes da data com celular, horários e o botão Enviar (em datas que não são hoje nem amanhã, só consulta).](d13-whatsapp-do-dia.png)

_WhatsApp - Enviar lembretes: pacientes da data com celular, horários e o botão Enviar (em datas que não são hoje nem amanhã, só consulta)._

O texto da mensagem é configurável em Definir mensagem. Clique nas variáveis para inserir no cursor: [nm] nome da clínica, [pa] nome do paciente, [dt] data da consulta, [hr] horários, [pr] profissionais, [ag] horário e profissional de cada agendamento e [br] quebra de linha. O botão Pré-visualizar mostra a mensagem com valores de exemplo (para paciente com um agendamento e com vários), Restaurar padrão volta ao texto original, e uma variável que não existe é avisada e bloqueia o salvamento.

![Definir mensagem: texto, botão Pré-visualizar e a lista de variáveis clicáveis.](d14-whatsapp-definir-mensagem.png)

_Definir mensagem: texto, botão Pré-visualizar e a lista de variáveis clicáveis._

![Janela "Colunas visíveis": marque as colunas da grade e, se preferir, os nomes longos completos em mais de uma linha.](d10-colunas.png)

_Janela "Colunas visíveis": marque as colunas da grade e, se preferir, os nomes longos completos em mais de uma linha._

![Janela "Exportar agenda (CSV)": escolha entre exportar com os filtros aplicados ou a agenda inteira.](d11-exportar.png)

_Janela "Exportar agenda (CSV)": escolha entre exportar com os filtros aplicados ou a agenda inteira._

> ⚠️ No computador, as linhas da grade são mais baixas (mais horários por tela). No celular e no tablet (toque) a altura continua a mesma, mais confortável para o dedo.

![Filtros da grade de agendamento.](d08-filtros.png)

_Filtros da grade de agendamento._

# 8. Impressões da agenda e seus objetivos

O ClinSis oferece impressões/relatórios da agenda para situações diferentes do dia a dia. A tabela resume qual usar em cada caso:

| Impressão | Onde encontrar | Objetivo |
|---|---|---|
| Atendimento Diário (PDF) | Acessar → Relatórios | Lista do dia, por profissional, com horário, paciente e campos de assinatura do responsável e convênio. Serve para a recepção conferir e colher assinaturas. |
| Marcação - Presença/Ausência (PDF) | Acessar → Relatórios | Lista de presença do dia: sessão, profissional, paciente, mãe e o status marcado. Serve para conferência de quem veio e quem faltou. |
| Marcação sessão dia (tela) | Acessar → Relatórios | Mostra na tela as sessões marcadas naquele dia: quem marcou, status, data da sessão e totais por status. Serve para auditar as marcações. |
| Horários do paciente (PDF) | Acessar → engrenagem da linha → Horários Pac. | Folha do paciente com os dias, horários e profissionais do mês. Serve para entregar ao paciente ou responsável. |
| Exportar agenda (CSV) | Acessar → Exportar | Leva a agenda para planilha, com filtros ou completa, para análises próprias. |
| Relatório da Agenda (tela) | Agenda → Relatório (na linha do mês) | Resumo do mês: agendamentos, pacientes, sessões, presentes, ausentes e desmarcações, por profissional ou todos. |
| Relatórios de Agenda (menu Relatórios) | Relatórios → Agenda | Marcação Sessão Dia, Sessões Faturamento, Qtd. Marcação Agenda, Presença Diária, Atendimentos Sequenciais e Graf. Presença (gráfico de presença, agora também neste painel), com filtros próprios. |

## Relatórios do dia (Agenda → Acessar → Relatórios)

Escolha a data (dentro do mês da agenda) e o tipo: "Atendimento Diário", "Marcação - Presença/Ausência" ou "Marcação sessão dia". Os dois primeiros baixam um PDF; o terceiro abre na tela (botão Visualizar).

![Janela Relatórios: data da agenda e tipo de relatório.](d09b-relatorios-presenca.png)

_Janela Relatórios: data da agenda e tipo de relatório._

## Atendimento Diário

Mostra o dia da semana escolhido (ex.: QUARTA-FEIRA 23/09/2026) e, para cada profissional, os pacientes por horário, com colunas para assinatura do responsável e convênio e uma linha final ASSINATURA DO PROFISSIONAL. É a folha de presença impressa da recepção.

![PDF do Atendimento Diário.](e-atendimento-diario.png)

_PDF do Atendimento Diário._

## Marcação - Presença/Ausência

Lista as sessões marcadas na data escolhida, com sessão, profissional, paciente, mãe e o status (PRESENTE, AUSENTE…).

![PDF da Lista de presença do dia.](e-presenca-ausencia.png)

_PDF da Lista de presença do dia._

## Marcação sessão dia (na tela)

Mostra data/hora em que cada marcação foi feita, profissional, paciente, usuário que marcou, status e data da sessão, com o total por status no rodapé. Ajuda a saber quem registrou o quê.

![Marcação do mês/dia: usuário responsável, status e totais.](e03-marcacao-sessao-dia.png)

_Marcação do mês/dia: usuário responsável, status e totais._

## Horários do paciente

Impressão individual: mês/ano, clínica, nome do paciente, usuário que gerou e a lista de dias da semana com horário e profissional. É o "comprovante" dos dias e horários do paciente.

![PDF Horários do paciente (trecho superior).](e-horarios-paciente.png)

_PDF Horários do paciente (trecho superior)._

## Relatório da Agenda e relatórios no menu Relatórios

![Agenda → Relatório: cartões-resumo do mês, com filtro por profissional.](e05-relatorio-agenda.png)

_Agenda → Relatório: cartões-resumo do mês, com filtro por profissional._

![Menu Relatórios: o bloco "Agenda" reúne os relatórios de acompanhamento.](f01-relatorios.png)

_Menu Relatórios: o bloco "Agenda" reúne os relatórios de acompanhamento._

![Exemplo: Relatório - Presença Diária, com filtros de usuário, profissional, paciente, data, particular e método.](g01-presenca-diaria.png)

_Exemplo: Relatório - Presença Diária, com filtros de usuário, profissional, paciente, data, particular e método._

> ⚠️ A Lista simples de pacientes do dia (link na tela Agenda) existe para o perfil Profissional e mostra somente os pacientes do próprio profissional naquele dia.

# 9. Resumo: da implantação ao primeiro agendamento

| Passo | Ação | Onde |
|---|---|---|
| 1 | Conferir os dados da clínica | Cadastros → Clínica |
| 2 | Cadastrar setores | Cadastros → Setores |
| 3 | Cadastrar especialidades e operadoras | Configurações → Especialidade; Cadastros → Operadoras |
| 4 | Cadastrar profissionais e pacientes | Cadastros → Profissionais / Pacientes |
| 5 | Cadastrar os horários da clínica | Configurações → Horários (Gerar Horários) |
| 6 | Criar os acessos da equipe | Cadastros → Acessos |
| 7 | Criar a agenda do mês | Agenda → Novo |
| 8 | Definir os horários de cada profissional | Agenda → Horários |
| 9 | Vincular os pacientes aos horários | Agenda → Acessar → (+) |
| 10 | Marcar presença/ausência a cada sessão | Acessar → engrenagem → Sessão |
| 11 | Imprimir/conferir | Acessar → Relatórios; Relatórios → Agenda |

> ⚠️ A partir do segundo mês, o caminho é bem mais curto: criar a agenda copiando a anterior (passo 7 com "Copiar agenda anterior") já traz horários e pacientes. Só é preciso ajustar as exceções.

# Anexo técnico (somente versão completa)

| Assunto | Detalhe técnico |
|---|---|
| Cópia da agenda | Ao criar com "Copiar agenda anterior", a API chama a stored procedure AgendaAbertura, que cria a linha em Agenda (com IdAgendaCopy apontando para a origem), copia AgendaProfissionalDia (horários) e AgendaProfissionalDiaPac (pacientes vinculados) e, nesta última, zera IDSTATUS_S1..S5 (-1) e DATAS1..S5 (nulas). |
| Modo de cópia | O campo Clinica.CopiaAgenda define o que é copiado: T = tudo, S = só horários semanais (Data = 1900-01-01), D = só horários por data específica. |
| Unicidade | A API impede duas agendas no mesmo mês/ano da clínica (mensagem "Já existe uma agenda criada para..."). |
| Horários da clínica | Tabela de horários ativos consultada na montagem da grade de Horários do profissional (tela Configurações → Horários, rota /aux/horarios). |
| Perfis (IdPerfil) | Profissional = 10, Atendente = 20, Administrador = 50. Não é permitido 50 + 20 (nem 20 + 50) como principal + secundário. |
| Rotas do front | /agenda, /agenda/profissional, /agendamento, /aux/horarios, /acessos, /acessos/permissoes, /acessos/bloqueiodias, /acessos/logs, /relatorio/agenda, /relatorios. |
| Impressões | Atendimento Diário: RelatorioController.PdfAgendaAtendimentoDia; Presença/Ausência: pdf/agenda/presentesAusentes (PresentesAusentesPDF); Horários do paciente: AgendaPacienteHorariosPDF. |
