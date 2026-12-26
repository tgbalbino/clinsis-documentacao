# WhatsApp - lembretes e confirmações

_Envio manual, lembrete automático, mensagem para ausentes e marketing pela API oficial da Meta: configuração, templates, consentimento e acompanhamento_

Versão 2.0 — 26/12/2026

O ClinSis avisa os pacientes de seus agendamentos por WhatsApp de duas formas: o envio manual, em que a recepção abre o WhatsApp com a mensagem pronta e envia com um clique, e o envio automático pela API oficial da Meta (WhatsApp Business Platform), em que o sistema envia sozinho o lembrete do dia seguinte e o paciente confirma ou avisa que não poderá ir por um link. Este documento explica as duas formas, o que a clínica precisa ter na Meta, como configurar, como acompanhar e os erros mais comuns.

Assista ao vídeo narrado desta rotina: [https://youtu.be/3fuqBFBW-rE](https://youtu.be/3fuqBFBW-rE)

---

## Visão geral: dois modos de envio

| Modo | Como funciona | Quando usar |
|---|---|---|
| Manual | A recepção abre Enviar lembretes, vê os pacientes agendados de hoje ou de amanhã, clica em Enviar e o WhatsApp do próprio computador ou celular abre com a mensagem pronta. Quem envia é a pessoa. | Clínica sem conta na Meta, ou para casos pontuais. |
| Automático (Meta) | O sistema envia sozinho, no horário configurado, um lembrete com os agendamentos do dia seguinte usando a API oficial da Meta. O paciente confirma pelo botão da mensagem. | Clínica com conta e número comerciais na Meta. Envio em escala e com acompanhamento. |

> ⚠️ Só o perfil Administrador configura. O envio automático exige que o paciente tenha autorizado o recebimento por WhatsApp no cadastro (veja o capítulo de consentimento).

## Onde fica no sistema

| Campo / Label na tela | Origem no banco de dados (fórmula) | Onde é calculado |
|---|---|---|
| Configurações → WhatsApp | Painel com o resumo de mensagens, a definição da mensagem, o envio manual de lembretes e o telefone/chave da integração antiga (WhatsGW). | Administrador |
| Agenda → Enviar lembretes | Atalho para a tela de envio manual dos lembretes de hoje e de amanhã. | Recepção / Administrador |
| Configurações → WhatsApp Meta | Seis abas: Configuração (conta da Meta, lembrete e filtros), Templates, Disparos, Mensagens, Marketing e Ausentes. | Administrador |
| Cadastros → Pacientes → Dados principais | A opção Não autorizo receber lembretes e confirmações por WhatsApp, logo abaixo dos telefones. O envio usa o Celular 1. | Recepção / Administrador |
| Agenda → faixa Respostas (e Mais opções → Respostas WhatsApp) | Resumo do dia na própria Agenda e, ao abrir, as respostas dos pacientes de ontem, hoje e amanhã, com o botão Reenviar para as mensagens que falharam. | Recepção / Administrador |

![Painel WhatsApp: cartões de resumo, mensagem de aviso, lembretes do dia (envio manual) e integração antiga.](00-painel-whatsapp.png)

_Painel WhatsApp: cartões de resumo, mensagem de aviso, lembretes do dia (envio manual) e integração antiga._

## 1. Envio manual

## Enviar lembretes

No painel, em Lembretes do dia (envio manual), clique em Acessar (ou use o botão Enviar lembretes da Agenda). Escolha a data (as setas mudam o dia; Hoje volta para hoje), se quiser filtre pelo paciente e clique na lupa. A lista mostra cada paciente com o celular e todos os horários e profissionais do dia. O botão verde Enviar abre o WhatsApp no navegador com a mensagem pronta; o envio é feito por você. O envio só é liberado para hoje e para amanhã: nas demais datas a tela serve apenas para consulta e mostra um aviso em amarelo.

![Enviar lembretes: um paciente por linha, com os horários do dia. Em datas que não são hoje nem amanhã, aparece o aviso de que a tela é só para consulta.](01-manual-lembretes-do-dia.png)

_Enviar lembretes: um paciente por linha, com os horários do dia. Em datas que não são hoje nem amanhã, aparece o aviso de que a tela é só para consulta._

## Definir a mensagem

Em Definir mensagem escreva o texto que será usado nos avisos manuais. Os campos entre chaves são trocados automaticamente pelos dados do paciente e do agendamento.

![Definir mensagem: texto padrão do aviso de agendamento.](02-manual-definir-mensagem.png)

_Definir mensagem: texto padrão do aviso de agendamento._

## 2. Envio automático pela Meta: o que a clínica precisa ter

> ⚠️ Dois caminhos para ligar a conta. Na aba Configuração, o campo App da Meta define como a clínica se conecta: App próprio da clínica (padrão), em que a clínica cria o aplicativo na Meta e informa o App Secret; ou App do Clinsis, em que a clínica não precisa criar conta de desenvolvedor: basta atribuir a conta do WhatsApp ao Clinsis como parceiro. O segundo caminho está explicado logo após o passo a passo resumido.

O envio automático usa a WhatsApp Business Platform (Cloud API), o serviço oficial da Meta para empresas. A clínica precisa criar e manter esta estrutura na Meta; o ClinSis apenas usa os dados dela. Você precisa de:

| Item | O que é | Onde criar |
|---|---|---|
| Conta Meta e Portfólio Empresarial | Conta de um responsável da clínica (Facebook) e o portfólio empresarial (Business Portfolio) que representa a clínica. É a "dona" de tudo o mais. | business.facebook.com |
| Aplicativo Meta | Aplicativo do tipo Empresa, com o produto WhatsApp adicionado. É o que gera o acesso à API. | developers.facebook.com/apps |
| Conta do WhatsApp Business (WABA) | Conta que reúne os números e os templates da clínica. Gera o WABA ID. | Painel do aplicativo → WhatsApp → Configuração da API |
| Número de telefone comercial | Número da clínica que será o remetente. Gera o Phone Number ID. | Mesmo painel: "Adicionar número de telefone" |
| Forma de pagamento | Cartão para pagar as mensagens enviadas (a Meta cobra por mensagem de template entregue). | Meta Business Suite → Configurações → Cobrança e pagamentos |
| Token de acesso permanente | Chave que autoriza o ClinSis a enviar mensagens pela conta. Criada por um Usuário do sistema. | Configurações do negócio → Usuários → Usuários do sistema |
| Template aprovado | Modelo de mensagem aprovado pela Meta. Só mensagens de template aprovado podem ser iniciadas pela clínica. | WhatsApp Manager → Modelos de mensagem (ou pelo ClinSis, aba Templates) |

> ⚠️ As telas da Meta mudam com frequência e os nomes dos menus podem variar. Em caso de dúvida, siga a documentação oficial em developers.facebook.com/docs/whatsapp. Este manual não traz imagens do site da Meta porque o acesso exige o login da clínica.

## Sobre o número comercial

| Regra | Detalhe |
|---|---|
| Número da empresa | Use um número que pertença à clínica, com código do país e DDD (por exemplo, +55 32 ...). Pode ser celular ou linha fixa. |
| Precisa receber o código de verificação | A Meta confirma o número por SMS ou por ligação de voz. Linha fixa só funciona pela ligação. |
| Não pode estar em uso no aplicativo WhatsApp | Um número ativo no WhatsApp comum precisa ter a conta excluída antes de ser cadastrado na API. Para o WhatsApp Business (aplicativo) existe a opção de coexistência; confirme as condições com a Meta antes de decidir. |
| Nome de exibição | É o nome que o paciente vê. Precisa ser aprovado e representar a clínica. |
| Limites | Um portfólio novo pode ter poucos números e um limite inicial de conversas por dia. Com a verificação da empresa concluída, os limites aumentam. |

> ⚠️ Use, de preferência, um número exclusivo para o envio automático. Pacientes podem responder a mensagem; quem atende essas respostas deve ser definido pela clínica.

## Passo a passo resumido na Meta

| Passo | O que fazer |
|---|---|
| 1 | Crie ou acesse o Portfólio Empresarial da clínica em business.facebook.com e, se pedido, faça a verificação da empresa. |
| 2 | Em developers.facebook.com/apps crie um aplicativo do tipo Empresa, vinculado a esse portfólio, e adicione o produto WhatsApp. |
| 3 | Em WhatsApp → Configuração da API, adicione o número de telefone, informe o nome de exibição e confirme o código recebido por SMS ou ligação. |
| 4 | Anote o WABA ID e o Phone Number ID mostrados nessa tela. |
| 5 | Cadastre a forma de pagamento na conta do WhatsApp Business. |
| 6 | Nas Configurações do negócio, crie um Usuário do sistema administrador, atribua a ele o aplicativo e a conta do WhatsApp e gere o token sem expiração com as permissões whatsapp_business_messaging, whatsapp_business_management e business_management. Guarde o token em local seguro; ele é mostrado uma única vez. |
| 7 | Informe à equipe do ClinSis o endereço de retorno (webhook) e a chave de verificação que ela fornecer, e cadastre-os no aplicativo em WhatsApp → Configuração → Webhook, assinando o campo messages. É por ele que o sistema recebe entregas, leituras e falhas. |

## Alternativa sem conta de desenvolvedor: App do Clinsis

Escolhendo App do Clinsis em App da Meta, a tela mostra o passo a passo e dispensa a criação do aplicativo na Meta (passos 2 e 7 acima). O sistema usa o App Secret e o token de verificação do Clinsis, e o token de acesso passa a ser o do Clinsis.

| Passo | O que fazer |
|---|---|
| 1 | No WhatsApp Manager (business.facebook.com), tenha a conta do WhatsApp Business e o número da clínica. |
| 2 | Em Configurações do negócio → Contas → Contas do WhatsApp, abra a conta e use Atribuir parceiro, dando controle total ao Clinsis. O ID do negócio do Clinsis aparece na própria tela (com botão para copiar); se não aparecer, peça ao suporte. |
| 3 | Cadastre a forma de pagamento na conta do WhatsApp: a cobrança das conversas é da clínica. |
| 4 | No ClinSis, informe o WABA ID e o Phone Number ID (WhatsApp Manager → Telefones) e salve. Deixe o access token em branco para usar o do Clinsis. |
| 5 | Avise o suporte do Clinsis para liberar a conta. Depois clique em Verificar conexão e em Inscrever webhook. |

## 3. Configuração no ClinSis

Em Configurações → WhatsApp Meta, aba Configuração. No alto, um quadro de ativação mostra o que ainda falta: WABA ID e Phone Number ID, token salvo, link público de confirmação, template aprovado vinculado ao lembrete, integração ativa e lembrete de agendamento ativo. As etiquetas API e Envio automático indicam se o servidor está pronto e se o envio está ligado.

![Configuração: lista de verificação da ativação, dados da conta da Meta e ajustes do lembrete.](03-meta-configuracao.png)

_Configuração: lista de verificação da ativação, dados da conta da Meta e ajustes do lembrete._

| Campo | O que informar |
|---|---|
| Integração ativa | Liga ou desliga a integração para a clínica. |
| App da Meta | App próprio da clínica (padrão) ou App do Clinsis (veja a alternativa sem conta de desenvolvedor). |
| WABA ID / Phone Number ID / Número de exibição | Dados anotados na Meta (passo 4). O número de exibição é o telefone que o paciente vê. |
| Access token | Token do usuário do sistema (passo 6). Depois de salvo, o campo fica em branco e aparece "Token salvo"; deixe em branco para mantê-lo. Se o ClinSis já fornece um token próprio para a clínica, o campo é opcional e a tela mostra "Usando o token do Clinsis"; para usar o token da própria clínica, cole-o e salve. |
| Lembrete de agendamento (chave) | Liga o lembrete automático. Sem ela nada é enviado. |
| Gerar lembretes às | Horário em que o sistema prepara os lembretes dos agendamentos do dia seguinte (por exemplo, 08:00). |
| Template do lembrete | Template aprovado que será usado. Pelo botão Ver texto vê-se como o paciente o recebe. |

Depois de preencher, clique em Testar conexão para conferir se a Meta aceita os dados e em Salvar configuração. Os botões Verificar conexão, Verificar webhook e Inscrever webhook conferem e ligam o retorno de entrega e leitura. Se o WABA ID informado já estiver em uso por outra empresa no ClinSis, o sistema avisa ao salvar e pergunta se você quer continuar ou cancelar.

> ⚠️ O endereço público da página de confirmação, a chave do webhook e o segredo do aplicativo ficam no servidor e são configurados pela equipe técnica do ClinSis. Se o quadro de ativação indicar "API: pendente", solicite essa configuração.

![Ver texto: o corpo do template, as variáveis e como a mensagem aparece para o paciente.](04-meta-ver-texto.png)

_Ver texto: o corpo do template, as variáveis e como a mensagem aparece para o paciente._

## Filtros: quando não enviar o lembrete

Em Não enviar lembrete quando marque os valores do agendamento que devem ser ignorados: atendimento particular, forma de atendimento, plano, cooparticipativo, especialidades, tipos de marcação, método e programa (os quadros na própria tela de Configuração). Um agendamento que combine com qualquer valor marcado não gera lembrete.

## Quem recebe o lembrete

O lembrete automático é gerado uma vez por dia para os agendamentos do dia seguinte, por paciente: uma única mensagem reúne todos os horários do paciente. Só entram pacientes autorizados, com Celular 1 válido, e que não sejam barrados pelos filtros acima. Quando há pacientes com celular inválido, o sistema avisa os administradores pelo sino e por e-mail. Para o agendamento fixo (semanal), o lembrete só é gerado se existir a agenda do mês da consulta; sem a agenda daquele mês, o horário não gera lembrete. No link de confirmação, cada agendamento aparece como um item próprio.

## Simular próximos envios

O botão Simular próximos envios mostra, antes de salvar, quem receberia o lembrete na próxima geração, considerando os filtros marcados. Dá para trocar a data e pesquisar por nome ou telefone. O aviso em amarelo informa quantos pacientes têm agendamento mas não receberão por não terem a autorização de WhatsApp. A simulação não envia nada.

![Simulação: pacientes que receberiam o lembrete e quantos não receberão por falta de autorização.](06-meta-simulacao.png)

_Simulação: pacientes que receberiam o lembrete e quantos não receberão por falta de autorização._

## 4. Templates

Na Meta, a clínica só pode iniciar uma conversa com um template aprovado. Na aba Templates aparecem os modelos da conta com idioma, categoria e status. Use Sincronizar para trazer da Meta os modelos e a situação atual, e Novo template para criar um modelo e enviá-lo para análise. A coluna Usar na rotina vincula um template aprovado ao lembrete de agendamento.

![Templates: status de cada modelo e vínculo com a rotina de lembrete.](07-meta-templates.png)

_Templates: status de cada modelo e vínculo com a rotina de lembrete._

| Item | Explicação |
|---|---|
| Categoria | Utilidade (avisos sobre algo já contratado, como um agendamento), Marketing (promoções) ou Autenticação. O lembrete deve ser de Utilidade. |
| Status | Em análise (a Meta responde em até cerca de 24 horas), Aprovado ou Rejeitado. Só template aprovado envia. |
| Variáveis | O lembrete usa quatro: 1 nome do paciente, 2 nome da clínica, 3 data dos agendamentos, 4 horários e profissionais. |
| Botão | O template de confirmação tem o botão Confirmar meus horários, que abre a página pública de confirmação. |
| Texto fixo | O texto aprovado não pode ser alterado. Para mudar, crie um novo template e vincule-o. |
| Testar | Envia o template escolhido para um número de teste informado. Use com cuidado: é um envio real e pode ser cobrado. |

## Criar um template pelo sistema

O botão Novo template abre a janela de criação. No alto há modelos prontos: lembrete com confirmação, contato após ausência, link de assinatura de documento e marketing simples; clique em Usar modelo e o formulário é preenchido, podendo ser ajustado. Também dá para carregar um rascunho salvo antes.

![Novo template: modelos prontos, nome, idioma, categoria e rotina do sistema.](07b-novo-template.png)

_Novo template: modelos prontos, nome, idioma, categoria e rotina do sistema._

| Campo | Como preencher |
|---|---|
| Nome | Letras minúsculas, números e sublinhado (por exemplo, lembrete_consulta). |
| Idioma e Categoria | Português (BR), Inglês (EUA) ou Espanhol; Utilidade ou Marketing. |
| Rotina do sistema | Liga o template a uma rotina: Lembrete de agendamento, Mensagem após ausência, Link de assinatura de documento ou Marketing. Em Nenhuma, o template não tem automação. |
| Tipo de cabeçalho | Sem mídia ou com imagem; no marketing, a mídia é enviada junto com cada campanha. |
| Texto, rodapé, botões e variáveis | O texto aceita variáveis numeradas ({{1}}, {{2}}...), com exemplos; é possível incluir rodapé e botões. A rotina define quantas variáveis o template precisa ter. |
| Salvar rascunho / Enviar para aprovação | Salvar rascunho guarda para terminar depois; Enviar para aprovação manda o modelo para a análise da Meta. Depois, use Sincronizar para atualizar o status. |

O botão Excluir de cada linha remove o template na Meta e no sistema. Antes, a janela analisa o que será afetado: se uma rotina usa o template, ela é desvinculada e deixa de enviar até você vincular outro aprovado; e, depois de excluído, a Meta pode impedir criar outro com o mesmo nome e idioma por um período. Como a ação não pode ser desfeita, é preciso marcar Entendo que não poderei desfazer a exclusão para liberar o botão Excluir definitivamente.

![Excluir template: aviso das rotinas afetadas e confirmação obrigatória.](07c-excluir-template.png)

_Excluir template: aviso das rotinas afetadas e confirmação obrigatória._

## 5. Consentimento do paciente

O consentimento funciona por exclusão (opt-out): o paciente é considerado autorizado até pedir para não receber. No cadastro do paciente, em Dados principais, logo abaixo dos telefones, marque Não autorizo receber lembretes e confirmações por WhatsApp quando ele recusar; um selo ao lado mostra a situação (Autorizado ou não). O envio usa o Celular 1 do cadastro, que precisa ser um número válido: o antigo campo "Celular para WhatsApp" deixou de existir.

![Cadastro do paciente: a opção "Não autorizo receber lembretes e confirmações por WhatsApp" e o selo de situação, abaixo do Celular 1.](11b-paciente-consentimento.png)

_Cadastro do paciente: a opção "Não autorizo receber lembretes e confirmações por WhatsApp" e o selo de situação, abaixo do Celular 1._

Na lista de pacientes, a coluna com o ícone do WhatsApp mostra com um visto verde quem já autorizou e com um X vermelho quem não autorizou. O filtro da lista permite ver só os que autorizaram ou só os que não autorizaram.

![Lista de pacientes: coluna WhatsApp indica quem autorizou o recebimento.](10-pacientes-lista.png)

_Lista de pacientes: coluna WhatsApp indica quem autorizou o recebimento._

> ⚠️ Respeite sempre o pedido do paciente: quem não quiser receber deve ficar com a opção Não autorizo marcada. No marketing, o contato que responde sair é tratado como sem autorização e deixa de receber as campanhas. Registre os termos de consentimento da clínica conforme a LGPD e as regras do WhatsApp.

## 6. Confirmação feita pelo paciente

A mensagem enviada traz o botão Confirmar meus horários. Ele abre uma página pública, sem senha, em que o paciente vê seus agendamentos do dia e marca, em cada horário, Vou comparecer ou Não poderei ir. O link é individual e expira após alguns dias (por padrão, 2). Depois de expirar, o paciente precisa entrar em contato com a clínica. A confirmação fica registrada e aparece para a recepção na Agenda.

> ⚠️ A página de confirmação só funciona para clínicas com o módulo de WhatsApp Meta habilitado no contrato.

## 7. Como acompanhar

## Disparos

A aba traz Disparos e planejamentos: um disparo por dia de lembrete, e também as campanhas de marketing e os envios agendados para o futuro, com início, término, total de pacientes, enviadas, falhas, respostas e a situação. O filtro de período vai de Últimos 7 dias a Todos, e há Próximos 30 dias para ver o que está agendado. Ao abrir uma linha aparece o detalhe (pacientes autorizados, sem autorização, mensagens na fila, presenças confirmadas, ausências informadas, sem resposta) e o registro de informações, avisos e erros. Em um disparo agendado, Alterar data e hora fica disponível até 10 minutos antes do envio e Excluir agendamento até 5 minutos antes; a nova data precisa ter pelo menos 25 minutos de antecedência.

![Disparos e planejamentos: resumo de cada envio, com filtro de período.](08-meta-disparos.png)

_Disparos e planejamentos: resumo de cada envio, com filtro de período._

## Mensagens

Lista as mensagens recentes com data, paciente, destino, template, status, tentativas, eventos (envio, entrega e leitura) e a resposta ou erro devolvido pela Meta. Os botões acima filtram por situação.

![Mensagens: status de cada envio e, em caso de falha, o código e o motivo do erro.](09-meta-mensagens.png)

_Mensagens: status de cada envio e, em caso de falha, o código e o motivo do erro._

| Status | Significado |
|---|---|
| Pendente / Processando | Na fila para ser enviada ou sendo enviada agora. |
| Enviada | A Meta aceitou a mensagem. |
| Entregue | Chegou ao aparelho do paciente. |
| Lida | O paciente abriu a mensagem. |
| Falha | A mensagem não foi enviada. O motivo aparece na coluna Resposta/erro. |

## Respostas dos pacientes na Agenda

Na Agenda, uma faixa Respostas logo acima da lista mostra o resumo de hoje e de amanhã (ou "Nenhum lembrete enviado para este dia"), com o botão Detalhes. Também aparece nas telas de agenda do profissional. O botão Respostas WhatsApp (em Mais opções, no celular em Mais) abre a janela Respostas dos pacientes - WhatsApp Meta, com as abas Ontem, Hoje e Amanhã. Ela traz os contadores de agendamentos, enviadas, falhas, confirmados, não vão e sem resposta, e um filtro para listar só um desses grupos, inclusive Falha no envio. A recepção usa para ligar aos que não responderam e liberar horários dos que avisaram que não vêm.

![Agenda: a faixa Respostas, acima da lista, resume os lembretes do dia.](12a-agenda-botoes.png)

_Agenda: a faixa Respostas, acima da lista, resume os lembretes do dia._

![Respostas dos pacientes: abas Ontem, Hoje e Amanhã, contadores e lista por horário, com a resposta de cada paciente.](12-agenda-respostas-whatsapp.png)

_Respostas dos pacientes: abas Ontem, Hoje e Amanhã, contadores e lista por horário, com a resposta de cada paciente._

## Reenviar mensagens com falha

Quando uma mensagem falha, a linha mostra o motivo em português (por exemplo, número sem WhatsApp ou problema de pagamento na conta da Meta) e o botão Reenviar. Acima da lista, Reenviar falhas (n) reenvia de uma vez todas as mensagens com falha do dia. Antes de reenviar, o sistema pede confirmação.

| Regra do reenvio | Detalhe |
|---|---|
| Quando vale | Só para consultas de hoje e de amanhã. |
| Link novo | Cada reenvio gera um link de confirmação novo; o link enviado antes deixa de valer. |
| Limite | Cada mensagem pode ser reenviada manualmente até 3 vezes; depois disso o botão não aparece mais. |
| Uma mensagem por paciente | Uma mensagem cobre todos os agendamentos do paciente no dia; o botão aparece só na primeira linha dela. |
| Quem pode | Administrador e atendente, com o módulo WhatsApp Meta habilitado na clínica. |

> ⚠️ Se a falha continuar, o motivo indica o que corrigir: celular do paciente, pagamento da conta na Meta, template aprovado ou limite de envios. Corrija e use Reenviar novamente.

## 8. Marketing pelo WhatsApp

A aba Marketing envia uma campanha, agendada para uma data e hora, a contatos que autorizaram receber marketing. O fluxo tem três etapas: 1. Público, 2. Template e horário e 3. Resumo.

Etapa 1: importar contatos. Clique em Baixar modelo CSV, preencha as colunas nome, whatsapp e opt_in_marketing (sim ou não) e selecione o arquivo. O sistema confere cada linha e mostra os totais (Total, Elegíveis, Duplicados, Sem autorização e Bloqueados) e o motivo de cada contato que ficou de fora. Só é elegível quem tem opt-in "sim" no arquivo e autorização ativa no sistema.

![Importação do CSV: dois contatos elegíveis e três bloqueados (sem opt-in registrado, sem autorização e celular inválido).](13c-marketing-importado.png)

_Importação do CSV: dois contatos elegíveis e três bloqueados (sem opt-in registrado, sem autorização e celular inválido)._

| Situação do contato | Significado |
|---|---|
| Elegível | Pode receber a campanha. |
| SEM_OPT_IN | O opt-in de marketing não foi informado ou não há autorização ativa para esse número no sistema. |
| OPT_OUT | O contato não autorizou marketing (ou respondeu sair). |
| FORMATO_INVALIDO | Celular inválido. |
| DUPLICADO | O mesmo número já aparece no arquivo. |

Etapa 2: template e horário. Informe o nome da campanha e escolha um template de marketing aprovado. A tela mostra as variáveis do template (por exemplo, o nome do contato, preenchido automaticamente). Se o template tem cabeçalho de imagem, vídeo ou PDF, o campo Mídia desta campanha é obrigatório, com pré-visualização; se tem botão com link, informe a URL HTTPS do botão. Escolha a data e hora (o fuso é America/Sao_Paulo e o envio precisa ser agendado com pelo menos 25 minutos de antecedência).

![Template e horário: nome da campanha, template aprovado, mídia obrigatória e data e hora do envio.](13d-marketing-template.png)

_Template e horário: nome da campanha, template aprovado, mídia obrigatória e data e hora do envio._

Etapa 3: resumo. Mostra as mensagens previstas, os bloqueados, a data e hora, o template e o fuso. Ao clicar em Agendar, somente os contatos elegíveis entram na fila. A Meta pode rejeitar, limitar ou não entregar algumas mensagens; o resultado é acompanhado em Disparos e Mensagens. Se houver falhas que não sejam de número ou telefone, o disparo oferece o reenvio das falhas, com nova data e hora.

> ⚠️ Marketing só é enviado com template da categoria Marketing aprovado pela Meta, e o custo por mensagem de marketing costuma ser maior que o de utilidade. Consulte a tabela de preços atual da Meta.

## 9. Mensagem para ausentes

A aba Ausentes envia uma mensagem de contato aos pacientes que faltaram. Entram somente pacientes com a sessão marcada como AUSENTE na data escolhida: ausência justificada e sessão sem marcação não entram. Antes, cadastre e vincule um template de ausência (rotina Mensagem após ausência, na aba Templates; há um modelo pronto).

Envio manual. Escolha a data da ausência, filtre por Particular, Plano e Método (sem marcação: todos) e clique em Buscar ausentes. A tela mostra os totais (ausentes na data, dentro do filtro, elegíveis e não elegíveis) e a lista, com os horários, o plano, o método, o telefone mascarado e a situação. Marque os pacientes elegíveis (ou use Selecionar todos os elegíveis deste filtro) e clique em Enviar selecionados. O envio é enfileirado e acompanhado em Mensagens.

![Envio manual para ausentes: busca por data e filtros, com a lista de pacientes elegíveis.](14-ausentes-manual.png)

_Envio manual para ausentes: busca por data e filtros, com a lista de pacientes elegíveis._

Envio automático. Em Programação automática, ative a rotina, escolha o horário, se envia no mesmo dia ou no dia seguinte, o template aprovado e os filtros. No mesmo dia, entram somente as ausências registradas até o horário escolhido; as posteriores podem ser enviadas manualmente. A rotina envia uma mensagem por paciente e data de ausência. O botão Simular com a data selecionada mostra o resultado antes, e Salvar programação grava. A programação pode ficar desativada para usar só o envio manual.

![Programação automática do envio para ausentes: horário, momento do envio, template e filtros.](14b-ausentes-automatico.png)

_Programação automática do envio para ausentes: horário, momento do envio, template e filtros._

## Efetividade do aviso e dia sem expediente

Para saber se o lembrete vale a pena, existe a tela Relatórios → WhatsApp Meta → Efetividade do aviso (só administrador). Ela cruza o que aconteceu com a mensagem (enviada, entregue, lida, link aberto, resposta) com o que foi lançado na agenda (presente, faltou, desmarcou) e mostra a taxa de falta de quem recebeu o aviso e de quem não recebeu, as faltas evitadas (estimativa), o tempo mediano até responder e o custo por falta evitada. Veja o manual Efetividade do Aviso por WhatsApp.

Quando a data da consulta cai em feriado ou dia sem expediente da clínica, a simulação dos próximos envios e o link do paciente mostram o aviso de dia sem expediente, para o paciente não confirmar uma consulta que não vai acontecer.

## Erros comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| 131042 - Business eligibility payment issue | A conta do WhatsApp Business não tem forma de pagamento válida, ou há pendência de moeda, fuso ou dados fiscais. | Na Meta, cadastre ou regularize o pagamento da conta e tente novamente. |
| 131058 - Hello World só de números de teste | O template de exemplo hello_world só pode ser enviado pelo número de teste público da Meta. | Use o template do lembrete aprovado, não o hello_world. |
| Template não aparece ou não é aprovado | Ainda em análise, rejeitado ou não sincronizado. | Clique em Sincronizar; se rejeitado, crie um novo template ajustando o texto. |
| Ninguém recebe o lembrete | Lembrete desligado, sem template vinculado, pacientes sem autorização, filtros excluindo tudo ou envio automático desabilitado no servidor. | Confira o quadro de ativação, use Simular próximos envios e peça à equipe técnica para verificar o servidor. |
| Falha só em alguns pacientes | Número inválido ou sem WhatsApp. | Corrija o celular no cadastro do paciente e use Reenviar na janela de respostas da Agenda. |
| O botão Enviar está desabilitado no envio manual | A data escolhida não é hoje nem amanhã, ou o paciente está sem celular válido. | Escolha hoje ou amanhã; corrija o celular no cadastro. |
| Paciente com horário fixo não recebeu o lembrete | Não existe a agenda do mês da consulta para esse horário fixo. | Crie a agenda do mês e confira novamente em Simular próximos envios. |
| Entrega e leitura não atualizam | Webhook não configurado na Meta. | Refaça o passo 7 (ou use Verificar webhook e Inscrever webhook) e confirme a chave de verificação. |
| Contato do marketing aparece como SEM_OPT_IN | O opt-in não foi informado no arquivo ou não há autorização ativa para esse número. | Confira a coluna opt_in_marketing e o cadastro do paciente; só contatos autorizados recebem. |
| Não consigo avançar na etapa 2 do marketing | O template exige mídia ou link e eles não foram informados, ou a data é muito próxima. | Anexe a mídia, informe a URL HTTPS e escolha uma data com mais de 25 minutos de antecedência. |
| Ausente elegível não aparece na busca | A sessão não está marcada como AUSENTE (justificada e sem marcação ficam de fora) ou o celular é inválido. | Confira a marcação da sessão na Agenda e o Celular 1 do paciente. |

## Boas práticas

| Recomendação | Por quê |
|---|---|
| Faça uma homologação controlada antes de ligar para todos | Autorize poucos pacientes, use Simular próximos envios e confira Mensagens no dia seguinte. |
| Guarde o token com segurança | Quem tem o token envia mensagens em nome da clínica. Se vazar, gere um novo e atualize no sistema. |
| Monitore Disparos e Mensagens | Falhas de pagamento ou de template interrompem os envios. |
| Mantenha o texto sem dados sensíveis | O lembrete traz só nome, data e horários; não inclua diagnóstico ou valores. |
| Respeite a autorização do paciente | Quem pedir para não receber deve ficar com a opção "Não autorizo" marcada no cadastro. |
| Use marketing com parcimônia | Só contatos com opt-in e template de marketing aprovado; envie em horário comercial e evite repetir campanhas em curto prazo. |
| Confira os custos na Meta | A cobrança é por mensagem; mensagens de utilidade dentro de uma conversa aberta podem não ser cobradas. Consulte a tabela de preços atual da Meta. |

> ⚠️ O envio manual continua disponível a qualquer momento e não depende da Meta, o que o torna uma alternativa caso o envio automático esteja indisponível.
