# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '_scripts-comuns'))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = '2.0'
DATA = '26/12/2026'
TITULO = 'WhatsApp - lembretes e confirmações'
SUBTITULO = 'Envio manual, lembrete automático, mensagem para ausentes e marketing pela API oficial da Meta: configuração, templates, consentimento e acompanhamento'
VIDEO_NOME = "https://youtu.be/3fuqBFBW-rE"
INTRO = ('O ClinSis avisa os pacientes de seus agendamentos por <b>WhatsApp</b> de duas formas: o <b>envio manual</b>, '
         'em que a recepção abre o WhatsApp com a mensagem pronta e envia com um clique, e o <b>envio automático pela '
         'API oficial da Meta</b> (WhatsApp Business Platform), em que o sistema envia sozinho o lembrete do dia seguinte '
         'e o paciente confirma ou avisa que não poderá ir por um link. Este documento explica as duas formas, o que a '
         'clínica precisa ter na Meta, como configurar, como acompanhar e os erros mais comuns.')
RODAPE = ('Documento gerado por teste manual guiado em ambiente local de homologação, clínica de testes "Homologação" '
          '(Clínica 1), usuário administrador de teste. Números de telefone e identificadores da conta Meta foram '
          'ocultados nas imagens. Nenhuma mensagem foi enviada durante a captura.')

blocks = [
    ('h2', 'Visão geral: dois modos de envio'),
    ('tabelagen', ['Modo', 'Como funciona', 'Quando usar'], [
        ['Manual', 'A recepção abre <b>Enviar lembretes</b>, vê os pacientes agendados de hoje ou de amanhã, clica em <b>Enviar</b> e o WhatsApp do próprio computador ou celular abre com a mensagem pronta. Quem envia é a pessoa.', 'Clínica sem conta na Meta, ou para casos pontuais.'],
        ['Automático (Meta)', 'O sistema envia sozinho, no horário configurado, um lembrete com os agendamentos do dia seguinte usando a API oficial da Meta. O paciente confirma pelo botão da mensagem.', 'Clínica com conta e número comerciais na Meta. Envio em escala e com acompanhamento.'],
    ], [3, 9.5, 5]),
    ('aviso', 'Só o perfil <b>Administrador</b> configura. O envio automático exige que o paciente tenha <b>autorizado o recebimento</b> '
              'por WhatsApp no cadastro (veja o capítulo de consentimento).'),

    ('h2', 'Onde fica no sistema'),
    ('tabela', [
        ('Configurações → WhatsApp', 'Painel com o resumo de mensagens, a definição da mensagem, o envio manual de lembretes e o telefone/chave da integração antiga (WhatsGW).', 'Administrador'),
        ('Agenda → Enviar lembretes', 'Atalho para a tela de envio manual dos lembretes de hoje e de amanhã.', 'Recepção / Administrador'),
        ('Configurações → WhatsApp Meta', 'Seis abas: <b>Configuração</b> (conta da Meta, lembrete e filtros), <b>Templates</b>, <b>Disparos</b>, <b>Mensagens</b>, <b>Marketing</b> e <b>Ausentes</b>.', 'Administrador'),
        ('Cadastros → Pacientes → Dados principais', 'A opção <b>Não autorizo receber lembretes e confirmações por WhatsApp</b>, logo abaixo dos telefones. O envio usa o <b>Celular 1</b>.', 'Recepção / Administrador'),
        ('Agenda → faixa Respostas (e Mais opções → Respostas WhatsApp)', 'Resumo do dia na própria Agenda e, ao abrir, as respostas dos pacientes de ontem, hoje e amanhã, com o botão Reenviar para as mensagens que falharam.', 'Recepção / Administrador'),
    ]),
    ('img', '00-painel-whatsapp.png', 'Painel WhatsApp: cartões de resumo, mensagem de aviso, lembretes do dia (envio manual) e integração antiga.'),

    ('h2', '1. Envio manual'),
    ('h2', 'Enviar lembretes'),
    ('p', 'No painel, em <b>Lembretes do dia (envio manual)</b>, clique em <b>Acessar</b> (ou use o botão <b>Enviar lembretes</b> da Agenda). Escolha a data (as setas mudam o dia; '
          '<b>Hoje</b> volta para hoje), se quiser filtre pelo paciente e clique na lupa. A lista mostra cada paciente com o celular '
          'e todos os horários e profissionais do dia. O botão verde <b>Enviar</b> abre o WhatsApp no navegador com a mensagem pronta; '
          'o envio é feito por você. <b>O envio só é liberado para hoje e para amanhã</b>: nas demais datas a tela serve apenas para consulta e '
          'mostra um aviso em amarelo.'),
    ('img', '01-manual-lembretes-do-dia.png', 'Enviar lembretes: um paciente por linha, com os horários do dia. Em datas que não são hoje nem amanhã, aparece o aviso de que a tela é só para consulta.'),
    ('h2', 'Definir a mensagem'),
    ('p', 'Em <b>Definir mensagem</b> escreva o texto que será usado nos avisos manuais. Os campos entre chaves são trocados '
          'automaticamente pelos dados do paciente e do agendamento.'),
    ('img', '02-manual-definir-mensagem.png', 'Definir mensagem: texto padrão do aviso de agendamento.'),

    ('h2', '2. Envio automático pela Meta: o que a clínica precisa ter'),
    ('aviso', '<b>Dois caminhos para ligar a conta.</b> Na aba Configuração, o campo <b>App da Meta</b> define como a clínica se conecta: '
              '<b>App próprio da clínica</b> (padrão), em que a clínica cria o aplicativo na Meta e informa o App Secret; ou <b>App do Clinsis</b>, '
              'em que a clínica <b>não precisa criar conta de desenvolvedor</b>: basta atribuir a conta do WhatsApp ao Clinsis como parceiro. '
              'O segundo caminho está explicado logo após o passo a passo resumido.'),
    ('p', 'O envio automático usa a <b>WhatsApp Business Platform (Cloud API)</b>, o serviço oficial da Meta para empresas. '
          'A clínica precisa criar e manter esta estrutura <b>na Meta</b>; o ClinSis apenas usa os dados dela. Você precisa de:'),
    ('tabelagen', ['Item', 'O que é', 'Onde criar'], [
        ['Conta Meta e Portfólio Empresarial', 'Conta de um responsável da clínica (Facebook) e o portfólio empresarial (Business Portfolio) que representa a clínica. É a "dona" de tudo o mais.', 'business.facebook.com'],
        ['Aplicativo Meta', 'Aplicativo do tipo Empresa, com o produto WhatsApp adicionado. É o que gera o acesso à API.', 'developers.facebook.com/apps'],
        ['Conta do WhatsApp Business (WABA)', 'Conta que reúne os números e os templates da clínica. Gera o <b>WABA ID</b>.', 'Painel do aplicativo → WhatsApp → Configuração da API'],
        ['Número de telefone comercial', 'Número da clínica que será o remetente. Gera o <b>Phone Number ID</b>.', 'Mesmo painel: "Adicionar número de telefone"'],
        ['Forma de pagamento', 'Cartão para pagar as mensagens enviadas (a Meta cobra por mensagem de template entregue).', 'Meta Business Suite → Configurações → Cobrança e pagamentos'],
        ['Token de acesso permanente', 'Chave que autoriza o ClinSis a enviar mensagens pela conta. Criada por um <b>Usuário do sistema</b>.', 'Configurações do negócio → Usuários → Usuários do sistema'],
        ['Template aprovado', 'Modelo de mensagem aprovado pela Meta. Só mensagens de template aprovado podem ser iniciadas pela clínica.', 'WhatsApp Manager → Modelos de mensagem (ou pelo ClinSis, aba Templates)'],
    ], [4.2, 8.3, 5]),
    ('aviso', 'As telas da Meta mudam com frequência e os nomes dos menus podem variar. Em caso de dúvida, siga a documentação '
              'oficial em <b>developers.facebook.com/docs/whatsapp</b>. Este manual não traz imagens do site da Meta porque o acesso exige o login da clínica.'),

    ('h2', 'Sobre o número comercial'),
    ('tabelagen', ['Regra', 'Detalhe'], [
        ['Número da empresa', 'Use um número que pertença à clínica, com código do país e DDD (por exemplo, +55 32 ...). Pode ser celular ou linha fixa.'],
        ['Precisa receber o código de verificação', 'A Meta confirma o número por <b>SMS</b> ou por <b>ligação de voz</b>. Linha fixa só funciona pela ligação.'],
        ['Não pode estar em uso no aplicativo WhatsApp', 'Um número ativo no WhatsApp comum precisa ter a conta excluída antes de ser cadastrado na API. Para o WhatsApp Business (aplicativo) existe a opção de coexistência; confirme as condições com a Meta antes de decidir.'],
        ['Nome de exibição', 'É o nome que o paciente vê. Precisa ser aprovado e representar a clínica.'],
        ['Limites', 'Um portfólio novo pode ter poucos números e um limite inicial de conversas por dia. Com a <b>verificação da empresa</b> concluída, os limites aumentam.'],
    ], [5.5, 12]),
    ('aviso', 'Use, de preferência, um número exclusivo para o envio automático. Pacientes podem <b>responder</b> a mensagem; '
              'quem atende essas respostas deve ser definido pela clínica.'),

    ('h2', 'Passo a passo resumido na Meta'),
    ('tabelagen', ['Passo', 'O que fazer'], [
        ['1', 'Crie ou acesse o <b>Portfólio Empresarial</b> da clínica em business.facebook.com e, se pedido, faça a verificação da empresa.'],
        ['2', 'Em developers.facebook.com/apps crie um aplicativo do tipo <b>Empresa</b>, vinculado a esse portfólio, e adicione o produto <b>WhatsApp</b>.'],
        ['3', 'Em WhatsApp → Configuração da API, adicione o <b>número de telefone</b>, informe o nome de exibição e confirme o código recebido por SMS ou ligação.'],
        ['4', 'Anote o <b>WABA ID</b> e o <b>Phone Number ID</b> mostrados nessa tela.'],
        ['5', 'Cadastre a <b>forma de pagamento</b> na conta do WhatsApp Business.'],
        ['6', 'Nas Configurações do negócio, crie um <b>Usuário do sistema</b> administrador, atribua a ele o aplicativo e a conta do WhatsApp e gere o <b>token</b> sem expiração com as permissões whatsapp_business_messaging, whatsapp_business_management e business_management. Guarde o token em local seguro; ele é mostrado uma única vez.'],
        ['7', 'Informe à equipe do ClinSis o endereço de retorno (webhook) e a chave de verificação que ela fornecer, e cadastre-os no aplicativo em WhatsApp → Configuração → Webhook, assinando o campo <b>messages</b>. É por ele que o sistema recebe entregas, leituras e falhas.'],
    ], [1.6, 15.9]),

    ('h2', 'Alternativa sem conta de desenvolvedor: App do Clinsis'),
    ('p', 'Escolhendo <b>App do Clinsis</b> em <b>App da Meta</b>, a tela mostra o passo a passo e dispensa a criação do aplicativo na Meta (passos 2 e 7 acima). O sistema usa o App Secret e o token de verificação do Clinsis, e o token de acesso passa a ser o do Clinsis.'),
    ('tabelagen', ['Passo', 'O que fazer'], [
        ['1', 'No WhatsApp Manager (business.facebook.com), tenha a conta do WhatsApp Business e o número da clínica.'],
        ['2', 'Em <b>Configurações do negócio → Contas → Contas do WhatsApp</b>, abra a conta e use <b>Atribuir parceiro</b>, dando controle total ao Clinsis. O ID do negócio do Clinsis aparece na própria tela (com botão para copiar); se não aparecer, peça ao suporte.'],
        ['3', 'Cadastre a forma de pagamento na conta do WhatsApp: a cobrança das conversas é da clínica.'],
        ['4', 'No ClinSis, informe o <b>WABA ID</b> e o <b>Phone Number ID</b> (WhatsApp Manager → Telefones) e salve. Deixe o access token em branco para usar o do Clinsis.'],
        ['5', 'Avise o suporte do Clinsis para liberar a conta. Depois clique em <b>Verificar conexão</b> e em <b>Inscrever webhook</b>.'],
    ], [1.6, 15.9]),

    ('h2', '3. Configuração no ClinSis'),
    ('p', 'Em <b>Configurações → WhatsApp Meta</b>, aba <b>Configuração</b>. No alto, um quadro de <b>ativação</b> mostra o que ainda falta: '
          'WABA ID e Phone Number ID, token salvo, link público de confirmação, template aprovado vinculado ao lembrete, integração ativa e '
          'lembrete de agendamento ativo. As etiquetas <b>API</b> e <b>Envio automático</b> indicam se o servidor está pronto e se o envio está ligado.'),
    ('img', '03-meta-configuracao.png', 'Configuração: lista de verificação da ativação, dados da conta da Meta e ajustes do lembrete.'),
    ('tabelagen', ['Campo', 'O que informar'], [
        ['Integração ativa', 'Liga ou desliga a integração para a clínica.'],
        ['App da Meta', '<b>App próprio da clínica</b> (padrão) ou <b>App do Clinsis</b> (veja a alternativa sem conta de desenvolvedor).'],
        ['WABA ID / Phone Number ID / Número de exibição', 'Dados anotados na Meta (passo 4). O número de exibição é o telefone que o paciente vê.'],
        ['Access token', 'Token do usuário do sistema (passo 6). Depois de salvo, o campo fica em branco e aparece "Token salvo"; deixe em branco para mantê-lo. Se o ClinSis já fornece um token próprio para a clínica, o campo é opcional e a tela mostra "Usando o token do Clinsis"; para usar o token da própria clínica, cole-o e salve.'],
        ['Lembrete de agendamento (chave)', 'Liga o lembrete automático. Sem ela nada é enviado.'],
        ['Gerar lembretes às', 'Horário em que o sistema prepara os lembretes dos agendamentos do <b>dia seguinte</b> (por exemplo, 08:00).'],
        ['Template do lembrete', 'Template aprovado que será usado. Pelo botão <b>Ver texto</b> vê-se como o paciente o recebe.'],
    ], [5.5, 12]),
    ('p', 'Depois de preencher, clique em <b>Testar conexão</b> para conferir se a Meta aceita os dados e em <b>Salvar configuração</b>. '
          'Os botões <b>Verificar conexão</b>, <b>Verificar webhook</b> e <b>Inscrever webhook</b> conferem e ligam o retorno de entrega e leitura. '
          'Se o WABA ID informado já estiver em uso por outra empresa no ClinSis, o sistema avisa ao salvar e pergunta se você quer <b>continuar</b> ou <b>cancelar</b>.'),
    ('aviso', 'O endereço público da página de confirmação, a chave do webhook e o segredo do aplicativo ficam no servidor e são '
              'configurados pela equipe técnica do ClinSis. Se o quadro de ativação indicar "API: pendente", solicite essa configuração.'),
    ('img', '04-meta-ver-texto.png', 'Ver texto: o corpo do template, as variáveis e como a mensagem aparece para o paciente.'),

    ('h2', 'Filtros: quando não enviar o lembrete'),
    ('p', 'Em <b>Não enviar lembrete quando</b> marque os valores do agendamento que devem ser ignorados: atendimento particular, forma de atendimento, '
          'plano, cooparticipativo, especialidades, tipos de marcação, método e programa (os quadros na própria tela de Configuração). Um agendamento que combine com qualquer valor marcado não gera lembrete.'),

    ('h2', 'Quem recebe o lembrete'),
    ('p', 'O lembrete automático é gerado uma vez por dia para os agendamentos do <b>dia seguinte</b>, por paciente: uma única mensagem reúne todos os horários do paciente. '
          'Só entram pacientes autorizados, com <b>Celular 1</b> válido, e que não sejam barrados pelos filtros acima. Quando há pacientes com celular inválido, o sistema avisa os administradores pelo sino e por e-mail. Para o agendamento <b>fixo</b> (semanal), o lembrete só é gerado '
          'se existir a agenda do <b>mês da consulta</b>; sem a agenda daquele mês, o horário não gera lembrete. No link de confirmação, cada agendamento aparece como um item próprio.'),

    ('h2', 'Simular próximos envios'),
    ('p', 'O botão <b>Simular próximos envios</b> mostra, antes de salvar, quem receberia o lembrete na próxima geração, considerando os filtros marcados. '
          'Dá para trocar a data e pesquisar por nome ou telefone. O aviso em amarelo informa quantos pacientes têm agendamento mas <b>não receberão</b> por '
          'não terem a autorização de WhatsApp. A simulação não envia nada.'),
    ('img', '06-meta-simulacao.png', 'Simulação: pacientes que receberiam o lembrete e quantos não receberão por falta de autorização.'),

    ('h2', '4. Templates'),
    ('p', 'Na Meta, a clínica só pode iniciar uma conversa com um <b>template aprovado</b>. Na aba <b>Templates</b> aparecem os modelos da conta com idioma, '
          'categoria e status. Use <b>Sincronizar</b> para trazer da Meta os modelos e a situação atual, e <b>Novo template</b> para criar um modelo e enviá-lo '
          'para análise. A coluna <b>Usar na rotina</b> vincula um template aprovado ao lembrete de agendamento.'),
    ('img', '07-meta-templates.png', 'Templates: status de cada modelo e vínculo com a rotina de lembrete.'),
    ('tabelagen', ['Item', 'Explicação'], [
        ['Categoria', '<b>Utilidade</b> (avisos sobre algo já contratado, como um agendamento), <b>Marketing</b> (promoções) ou <b>Autenticação</b>. O lembrete deve ser de <b>Utilidade</b>.'],
        ['Status', 'Em análise (a Meta responde em até cerca de 24 horas), <b>Aprovado</b> ou <b>Rejeitado</b>. Só template aprovado envia.'],
        ['Variáveis', 'O lembrete usa quatro: 1 nome do paciente, 2 nome da clínica, 3 data dos agendamentos, 4 horários e profissionais.'],
        ['Botão', 'O template de confirmação tem o botão <b>Confirmar meus horários</b>, que abre a página pública de confirmação.'],
        ['Texto fixo', 'O texto aprovado não pode ser alterado. Para mudar, crie um novo template e vincule-o.'],
        ['Testar', 'Envia o template escolhido para um número de teste informado. Use com cuidado: é um envio real e pode ser cobrado.'],
    ], [3.2, 14.3]),

    ('h2', 'Criar um template pelo sistema'),
    ('p', 'O botão <b>Novo template</b> abre a janela de criação. No alto há <b>modelos prontos</b>: lembrete com confirmação, contato após ausência, link de assinatura de documento e marketing simples; '
          'clique em <b>Usar modelo</b> e o formulário é preenchido, podendo ser ajustado. Também dá para <b>carregar um rascunho</b> salvo antes.'),
    ('img', '07b-novo-template.png', 'Novo template: modelos prontos, nome, idioma, categoria e rotina do sistema.'),
    ('tabelagen', ['Campo', 'Como preencher'], [
        ['Nome', 'Letras minúsculas, números e sublinhado (por exemplo, lembrete_consulta).'],
        ['Idioma e Categoria', 'Português (BR), Inglês (EUA) ou Espanhol; <b>Utilidade</b> ou <b>Marketing</b>.'],
        ['Rotina do sistema', 'Liga o template a uma rotina: Lembrete de agendamento, Mensagem após ausência, Link de assinatura de documento ou Marketing. Em <b>Nenhuma</b>, o template não tem automação.'],
        ['Tipo de cabeçalho', '<b>Sem mídia</b> ou com imagem; no marketing, a mídia é enviada junto com cada campanha.'],
        ['Texto, rodapé, botões e variáveis', 'O texto aceita variáveis numeradas ({{1}}, {{2}}...), com exemplos; é possível incluir rodapé e botões. A rotina define quantas variáveis o template precisa ter.'],
        ['Salvar rascunho / Enviar para aprovação', '<b>Salvar rascunho</b> guarda para terminar depois; <b>Enviar para aprovação</b> manda o modelo para a análise da Meta. Depois, use Sincronizar para atualizar o status.'],
    ], [5, 12.5]),
    ('p', 'O botão <b>Excluir</b> de cada linha remove o template <b>na Meta e no sistema</b>. Antes, a janela analisa o que será afetado: se uma rotina usa o template, ela é <b>desvinculada</b> e deixa de enviar até você vincular outro aprovado; '
          'e, depois de excluído, a Meta pode impedir criar outro com o mesmo nome e idioma por um período. Como a ação não pode ser desfeita, é preciso marcar <b>Entendo que não poderei desfazer a exclusão</b> para liberar o botão <b>Excluir definitivamente</b>.'),
    ('img', '07c-excluir-template.png', 'Excluir template: aviso das rotinas afetadas e confirmação obrigatória.'),

    ('h2', '5. Consentimento do paciente'),
    ('p', 'O consentimento funciona por <b>exclusão (opt-out)</b>: o paciente é considerado <b>autorizado</b> até pedir para não receber. No cadastro do paciente, em <b>Dados principais</b>, logo abaixo dos telefones, '
          'marque <b>Não autorizo receber lembretes e confirmações por WhatsApp</b> quando ele recusar; um selo ao lado mostra a situação (Autorizado ou não). O envio usa o <b>Celular 1</b> do cadastro, '
          'que precisa ser um número válido: o antigo campo "Celular para WhatsApp" deixou de existir.'),
    ('img', '11b-paciente-consentimento.png', 'Cadastro do paciente: a opção "Não autorizo receber lembretes e confirmações por WhatsApp" e o selo de situação, abaixo do Celular 1.'),
    ('p', 'Na lista de pacientes, a coluna com o ícone do WhatsApp mostra com um visto verde quem já autorizou e com um X vermelho quem não autorizou. '
          'O filtro da lista permite ver só os que autorizaram ou só os que não autorizaram.'),
    ('img', '10-pacientes-lista.png', 'Lista de pacientes: coluna WhatsApp indica quem autorizou o recebimento.'),
    ('aviso', 'Respeite sempre o pedido do paciente: quem não quiser receber deve ficar com a opção <b>Não autorizo</b> marcada. '
              'No <b>marketing</b>, o contato que responde <b>sair</b> é tratado como sem autorização e deixa de receber as campanhas. Registre os termos de consentimento da clínica conforme a LGPD e as regras do WhatsApp.'),

    ('h2', '6. Confirmação feita pelo paciente'),
    ('p', 'A mensagem enviada traz o botão <b>Confirmar meus horários</b>. Ele abre uma página pública, sem senha, em que o paciente vê seus agendamentos '
          'do dia e marca, em cada horário, <b>Vou comparecer</b> ou <b>Não poderei ir</b>. O link é individual e <b>expira</b> após alguns dias (por padrão, 2). '
          'Depois de expirar, o paciente precisa entrar em contato com a clínica. A confirmação fica registrada e aparece para a recepção na Agenda.'),
    ('aviso', 'A página de confirmação só funciona para clínicas com o módulo de WhatsApp Meta habilitado no contrato.'),

    ('h2', '7. Como acompanhar'),
    ('h2', 'Disparos'),
    ('p', 'A aba traz <b>Disparos e planejamentos</b>: um disparo por dia de lembrete, e também as campanhas de marketing e os envios agendados para o futuro, com início, término, total de pacientes, enviadas, falhas, respostas e a situação. '
          'O filtro de período vai de <b>Últimos 7 dias</b> a <b>Todos</b>, e há <b>Próximos 30 dias</b> para ver o que está agendado. Ao abrir uma linha aparece o detalhe (pacientes autorizados, sem autorização, mensagens na fila, presenças confirmadas, ausências informadas, sem resposta) e o registro de informações, avisos e erros. '
          'Em um disparo agendado, <b>Alterar data e hora</b> fica disponível até 10 minutos antes do envio e <b>Excluir agendamento</b> até 5 minutos antes; a nova data precisa ter pelo menos 25 minutos de antecedência.'),
    ('img', '08-meta-disparos.png', 'Disparos e planejamentos: resumo de cada envio, com filtro de período.'),
    ('h2', 'Mensagens'),
    ('p', 'Lista as mensagens recentes com data, paciente, destino, template, status, tentativas, eventos (envio, entrega e leitura) e a resposta ou erro devolvido pela Meta. '
          'Os botões acima filtram por situação.'),
    ('img', '09-meta-mensagens.png', 'Mensagens: status de cada envio e, em caso de falha, o código e o motivo do erro.'),
    ('tabelagen', ['Status', 'Significado'], [
        ['Pendente / Processando', 'Na fila para ser enviada ou sendo enviada agora.'],
        ['Enviada', 'A Meta aceitou a mensagem.'],
        ['Entregue', 'Chegou ao aparelho do paciente.'],
        ['Lida', 'O paciente abriu a mensagem.'],
        ['Falha', 'A mensagem não foi enviada. O motivo aparece na coluna Resposta/erro.'],
    ], [4.5, 13]),
    ('h2', 'Respostas dos pacientes na Agenda'),
    ('p', 'Na Agenda, uma faixa <b>Respostas</b> logo acima da lista mostra o resumo de hoje e de amanhã (ou "Nenhum lembrete enviado para este dia"), com o botão <b>Detalhes</b>. '
          'Também aparece nas telas de agenda do profissional. O botão <b>Respostas WhatsApp</b> (em <b>Mais opções</b>, no celular em <b>Mais</b>) abre a janela '
          '<b>Respostas dos pacientes - WhatsApp Meta</b>, com as abas <b>Ontem</b>, <b>Hoje</b> e <b>Amanhã</b>. Ela traz os contadores de agendamentos, '
          'enviadas, falhas, <b>confirmados</b>, <b>não vão</b> e <b>sem resposta</b>, e um filtro para listar só um desses grupos, inclusive <b>Falha no envio</b>. '
          'A recepção usa para ligar aos que não responderam e liberar horários dos que avisaram que não vêm.'),
    ('img', '12a-agenda-botoes.png', 'Agenda: a faixa Respostas, acima da lista, resume os lembretes do dia.'),
    ('img', '12-agenda-respostas-whatsapp.png', 'Respostas dos pacientes: abas Ontem, Hoje e Amanhã, contadores e lista por horário, com a resposta de cada paciente.'),
    ('h2', 'Reenviar mensagens com falha'),
    ('p', 'Quando uma mensagem falha, a linha mostra o <b>motivo em português</b> (por exemplo, número sem WhatsApp ou problema de pagamento na conta da Meta) '
          'e o botão <b>Reenviar</b>. Acima da lista, <b>Reenviar falhas (n)</b> reenvia de uma vez todas as mensagens com falha do dia. Antes de reenviar, o sistema pede confirmação.'),
    ('tabelagen', ['Regra do reenvio', 'Detalhe'], [
        ['Quando vale', 'Só para consultas de <b>hoje</b> e de <b>amanhã</b>.'],
        ['Link novo', 'Cada reenvio gera um link de confirmação novo; o link enviado antes <b>deixa de valer</b>.'],
        ['Limite', 'Cada mensagem pode ser reenviada manualmente até <b>3 vezes</b>; depois disso o botão não aparece mais.'],
        ['Uma mensagem por paciente', 'Uma mensagem cobre todos os agendamentos do paciente no dia; o botão aparece só na primeira linha dela.'],
        ['Quem pode', 'Administrador e atendente, com o módulo WhatsApp Meta habilitado na clínica.'],
    ], [4.6, 12.9]),
    ('aviso', 'Se a falha continuar, o motivo indica o que corrigir: celular do paciente, pagamento da conta na Meta, template aprovado ou limite de envios. Corrija e use Reenviar novamente.'),

    ('h2', '8. Marketing pelo WhatsApp'),
    ('p', 'A aba <b>Marketing</b> envia uma campanha, agendada para uma data e hora, a contatos que autorizaram receber marketing. O fluxo tem três etapas: <b>1. Público</b>, <b>2. Template e horário</b> e <b>3. Resumo</b>.'),
    ('p', '<b>Etapa 1: importar contatos.</b> Clique em <b>Baixar modelo CSV</b>, preencha as colunas <b>nome</b>, <b>whatsapp</b> e <b>opt_in_marketing</b> (sim ou não) e selecione o arquivo. '
          'O sistema confere cada linha e mostra os totais (<b>Total</b>, <b>Elegíveis</b>, <b>Duplicados</b>, <b>Sem autorização</b> e <b>Bloqueados</b>) e o motivo de cada contato que ficou de fora. '
          'Só é elegível quem tem opt-in "sim" no arquivo <b>e</b> autorização ativa no sistema.'),
    ('img', '13c-marketing-importado.png', 'Importação do CSV: dois contatos elegíveis e três bloqueados (sem opt-in registrado, sem autorização e celular inválido).'),
    ('tabelagen', ['Situação do contato', 'Significado'], [
        ['Elegível', 'Pode receber a campanha.'],
        ['SEM_OPT_IN', 'O opt-in de marketing não foi informado ou não há autorização ativa para esse número no sistema.'],
        ['OPT_OUT', 'O contato não autorizou marketing (ou respondeu <b>sair</b>).'],
        ['FORMATO_INVALIDO', 'Celular inválido.'],
        ['DUPLICADO', 'O mesmo número já aparece no arquivo.'],
    ], [4.5, 13]),
    ('p', '<b>Etapa 2: template e horário.</b> Informe o <b>nome da campanha</b> e escolha um <b>template de marketing aprovado</b>. A tela mostra as variáveis do template (por exemplo, o nome do contato, preenchido automaticamente). '
          'Se o template tem cabeçalho de imagem, vídeo ou PDF, o campo <b>Mídia desta campanha</b> é obrigatório, com pré-visualização; se tem botão com link, informe a <b>URL HTTPS do botão</b>. '
          'Escolha a <b>data e hora</b> (o fuso é America/Sao_Paulo e o envio precisa ser agendado com pelo menos <b>25 minutos</b> de antecedência).'),
    ('img', '13d-marketing-template.png', 'Template e horário: nome da campanha, template aprovado, mídia obrigatória e data e hora do envio.'),
    ('p', '<b>Etapa 3: resumo.</b> Mostra as mensagens previstas, os bloqueados, a data e hora, o template e o fuso. Ao clicar em <b>Agendar</b>, somente os contatos elegíveis entram na fila. '
          'A Meta pode rejeitar, limitar ou não entregar algumas mensagens; o resultado é acompanhado em <b>Disparos</b> e <b>Mensagens</b>. Se houver falhas que não sejam de número ou telefone, o disparo oferece o <b>reenvio das falhas</b>, com nova data e hora.'),
    ('aviso', 'Marketing só é enviado com template da categoria <b>Marketing</b> aprovado pela Meta, e o custo por mensagem de marketing costuma ser maior que o de utilidade. Consulte a tabela de preços atual da Meta.'),

    ('h2', '9. Mensagem para ausentes'),
    ('p', 'A aba <b>Ausentes</b> envia uma mensagem de contato aos pacientes que <b>faltaram</b>. Entram somente pacientes com a sessão marcada como <b>AUSENTE</b> na data escolhida: ausência justificada e sessão sem marcação não entram. '
          'Antes, cadastre e vincule um template de ausência (rotina <b>Mensagem após ausência</b>, na aba Templates; há um modelo pronto).'),
    ('p', '<b>Envio manual.</b> Escolha a <b>data da ausência</b>, filtre por <b>Particular</b>, <b>Plano</b> e <b>Método</b> (sem marcação: todos) e clique em <b>Buscar ausentes</b>. A tela mostra os totais '
          '(ausentes na data, dentro do filtro, elegíveis e não elegíveis) e a lista, com os horários, o plano, o método, o telefone mascarado e a situação. Marque os pacientes elegíveis (ou use <b>Selecionar todos os elegíveis deste filtro</b>) e clique em <b>Enviar selecionados</b>. '
          'O envio é enfileirado e acompanhado em Mensagens.'),
    ('img', '14-ausentes-manual.png', 'Envio manual para ausentes: busca por data e filtros, com a lista de pacientes elegíveis.'),
    ('p', '<b>Envio automático.</b> Em <b>Programação automática</b>, ative a rotina, escolha o <b>horário</b>, se envia <b>no mesmo dia</b> ou <b>no dia seguinte</b>, o <b>template aprovado</b> e os filtros. '
          'No mesmo dia, entram somente as ausências registradas até o horário escolhido; as posteriores podem ser enviadas manualmente. A rotina envia uma mensagem por paciente e data de ausência. '
          'O botão <b>Simular com a data selecionada</b> mostra o resultado antes, e <b>Salvar programação</b> grava. A programação pode ficar desativada para usar só o envio manual.'),
    ('img', '14b-ausentes-automatico.png', 'Programação automática do envio para ausentes: horário, momento do envio, template e filtros.'),

    ('h2', 'Efetividade do aviso e dia sem expediente'),
    ('p', 'Para saber se o lembrete vale a pena, existe a tela <b>Relatórios → WhatsApp Meta → Efetividade do aviso</b> (só administrador). Ela cruza o que aconteceu com a mensagem '
          '(enviada, entregue, lida, link aberto, resposta) com o que foi lançado na agenda (presente, faltou, desmarcou) e mostra a taxa de falta de quem recebeu o aviso e de quem não recebeu, '
          'as faltas evitadas (estimativa), o tempo mediano até responder e o custo por falta evitada. Veja o manual <b>Efetividade do Aviso por WhatsApp</b>.'),
    ('p', 'Quando a data da consulta cai em <b>feriado ou dia sem expediente</b> da clínica, a <b>simulação dos próximos envios</b> e o <b>link do paciente</b> '
          'mostram o aviso de <b>dia sem expediente</b>, para o paciente não confirmar uma consulta que não vai acontecer.'),

    ('h2', 'Erros comuns'),
    ('tabelagen', ['Sintoma', 'Causa provável', 'O que fazer'], [
        ['131042 - Business eligibility payment issue', 'A conta do WhatsApp Business não tem forma de pagamento válida, ou há pendência de moeda, fuso ou dados fiscais.', 'Na Meta, cadastre ou regularize o pagamento da conta e tente novamente.'],
        ['131058 - Hello World só de números de teste', 'O template de exemplo hello_world só pode ser enviado pelo número de teste público da Meta.', 'Use o template do lembrete aprovado, não o hello_world.'],
        ['Template não aparece ou não é aprovado', 'Ainda em análise, rejeitado ou não sincronizado.', 'Clique em Sincronizar; se rejeitado, crie um novo template ajustando o texto.'],
        ['Ninguém recebe o lembrete', 'Lembrete desligado, sem template vinculado, pacientes sem autorização, filtros excluindo tudo ou envio automático desabilitado no servidor.', 'Confira o quadro de ativação, use Simular próximos envios e peça à equipe técnica para verificar o servidor.'],
        ['Falha só em alguns pacientes', 'Número inválido ou sem WhatsApp.', 'Corrija o celular no cadastro do paciente e use Reenviar na janela de respostas da Agenda.'],
        ['O botão Enviar está desabilitado no envio manual', 'A data escolhida não é hoje nem amanhã, ou o paciente está sem celular válido.', 'Escolha hoje ou amanhã; corrija o celular no cadastro.'],
        ['Paciente com horário fixo não recebeu o lembrete', 'Não existe a agenda do mês da consulta para esse horário fixo.', 'Crie a agenda do mês e confira novamente em Simular próximos envios.'],
        ['Entrega e leitura não atualizam', 'Webhook não configurado na Meta.', 'Refaça o passo 7 (ou use Verificar webhook e Inscrever webhook) e confirme a chave de verificação.'],
        ['Contato do marketing aparece como SEM_OPT_IN', 'O opt-in não foi informado no arquivo ou não há autorização ativa para esse número.', 'Confira a coluna opt_in_marketing e o cadastro do paciente; só contatos autorizados recebem.'],
        ['Não consigo avançar na etapa 2 do marketing', 'O template exige mídia ou link e eles não foram informados, ou a data é muito próxima.', 'Anexe a mídia, informe a URL HTTPS e escolha uma data com mais de 25 minutos de antecedência.'],
        ['Ausente elegível não aparece na busca', 'A sessão não está marcada como AUSENTE (justificada e sem marcação ficam de fora) ou o celular é inválido.', 'Confira a marcação da sessão na Agenda e o Celular 1 do paciente.'],
    ], [4.6, 6.8, 6.1]),

    ('h2', 'Boas práticas'),
    ('tabelagen', ['Recomendação', 'Por quê'], [
        ['Faça uma homologação controlada antes de ligar para todos', 'Autorize poucos pacientes, use Simular próximos envios e confira Mensagens no dia seguinte.'],
        ['Guarde o token com segurança', 'Quem tem o token envia mensagens em nome da clínica. Se vazar, gere um novo e atualize no sistema.'],
        ['Monitore Disparos e Mensagens', 'Falhas de pagamento ou de template interrompem os envios.'],
        ['Mantenha o texto sem dados sensíveis', 'O lembrete traz só nome, data e horários; não inclua diagnóstico ou valores.'],
        ['Respeite a autorização do paciente', 'Quem pedir para não receber deve ficar com a opção "Não autorizo" marcada no cadastro.'],
        ['Use marketing com parcimônia', 'Só contatos com opt-in e template de marketing aprovado; envie em horário comercial e evite repetir campanhas em curto prazo.'],
        ['Confira os custos na Meta', 'A cobrança é por mensagem; mensagens de utilidade dentro de uma conversa aberta podem não ser cobradas. Consulte a tabela de preços atual da Meta.'],
    ], [6.5, 11]),
    ('aviso', 'O envio manual continua disponível a qualquer momento e não depende da Meta, o que o torna uma alternativa caso o envio automático esteja indisponível.'),
]

render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_WhatsApp.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_WhatsApp_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, 'Documentacao_WhatsApp.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
