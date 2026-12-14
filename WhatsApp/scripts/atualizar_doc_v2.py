# -*- coding: utf-8 -*-
"""Aplica no doc.py as mudanças do manual WhatsApp v2.0 (dez/2026). Rode uma vez: python atualizar_doc_v2.py"""
import re

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo, vezes=1):
    global s
    assert s.count(antigo) >= 1, 'trecho não encontrado: ' + antigo[:70]
    s = s.replace(antigo, novo, vezes)


# --- versão e abertura
s = re.sub(r"VERSAO = '[^']*'", "VERSAO = '2.0'", s, count=1)
s = re.sub(r"DATA = '[^']*'", "DATA = '09/12/2026'", s, count=1)
trocar("SUBTITULO = 'Envio manual e envio automático pela API oficial da Meta: requisitos, configuração, templates, consentimento e acompanhamento'",
       "SUBTITULO = 'Envio manual, lembrete automático, mensagem para ausentes e marketing pela API oficial da Meta: configuração, templates, consentimento e acompanhamento'")

# --- onde fica
trocar("""        ('Tabelas Aux. → WhatsApp Meta', 'Configuração do envio automático: conta da Meta, lembrete, filtros, templates, disparos e mensagens.', 'Administrador'),
        ('Cadastros → Paciente → Dados principais', 'Campo Celular para WhatsApp e a autorização de recebimento, logo abaixo dos telefones.', 'Recepção / Administrador'),
        ('Agenda → Respostas WhatsApp (no celular: Mais → Respostas WhatsApp)', 'Respostas dos pacientes de ontem, hoje e amanhã, com o botão Reenviar para as mensagens que falharam.', 'Recepção / Administrador'),""",
       """        ('Tabelas Aux. → WhatsApp Meta', 'Seis abas: <b>Configuração</b> (conta da Meta, lembrete e filtros), <b>Templates</b>, <b>Disparos</b>, <b>Mensagens</b>, <b>Marketing</b> e <b>Ausentes</b>.', 'Administrador'),
        ('Cadastros → Paciente → Dados principais', 'A opção <b>Não autorizo receber lembretes e confirmações por WhatsApp</b>, logo abaixo dos telefones. O envio usa o <b>Celular 1</b>.', 'Recepção / Administrador'),
        ('Agenda → faixa Respostas (e Mais opções → Respostas WhatsApp)', 'Resumo do dia na própria Agenda e, ao abrir, as respostas dos pacientes de ontem, hoje e amanhã, com o botão Reenviar para as mensagens que falharam.', 'Recepção / Administrador'),""")

# --- seção 2: dois caminhos
trocar("""    ('h2', '2. Envio automático pela Meta: o que a clínica precisa ter'),
    ('p', 'O envio automático usa""", """    ('h2', '2. Envio automático pela Meta: o que a clínica precisa ter'),
    ('aviso', '<b>Dois caminhos para ligar a conta.</b> Na aba Configuração, o campo <b>App da Meta</b> define como a clínica se conecta: '
              '<b>App próprio da clínica</b> (padrão), em que a clínica cria o aplicativo na Meta e informa o App Secret; ou <b>App do Clinsis</b>, '
              'em que a clínica <b>não precisa criar conta de desenvolvedor</b>: basta atribuir a conta do WhatsApp ao Clinsis como parceiro. '
              'O segundo caminho está explicado logo após o passo a passo resumido.'),
    ('p', 'O envio automático usa""")

trocar("""    ('h2', 'Filtros: quando não enviar o lembrete'),""", """    ('h2', 'Alternativa sem conta de desenvolvedor: App do Clinsis'),
    ('p', 'Escolhendo <b>App do Clinsis</b> em <b>App da Meta</b>, a tela mostra o passo a passo e dispensa a criação do aplicativo na Meta (passos 2 e 7 acima). O sistema usa o App Secret e o token de verificação do Clinsis, e o token de acesso passa a ser o do Clinsis.'),
    ('tabelagen', ['Passo', 'O que fazer'], [
        ['1', 'No WhatsApp Manager (business.facebook.com), tenha a conta do WhatsApp Business e o número da clínica.'],
        ['2', 'Em <b>Configurações do negócio → Contas → Contas do WhatsApp</b>, abra a conta e use <b>Atribuir parceiro</b>, dando controle total ao Clinsis. O ID do negócio do Clinsis aparece na própria tela (com botão para copiar); se não aparecer, peça ao suporte.'],
        ['3', 'Cadastre a forma de pagamento na conta do WhatsApp: a cobrança das conversas é da clínica.'],
        ['4', 'No ClinSis, informe o <b>WABA ID</b> e o <b>Phone Number ID</b> (WhatsApp Manager → Telefones) e salve. Deixe o access token em branco para usar o do Clinsis.'],
        ['5', 'Avise o suporte do Clinsis para liberar a conta. Depois clique em <b>Verificar conexão</b> e em <b>Inscrever webhook</b>.'],
    ], [1.6, 15.9]),

    ('h2', 'Filtros: quando não enviar o lembrete'),""".replace("    ('h2', 'Filtros: quando não enviar o lembrete'),", "    ('h2', '3. Configuração no ClinSis'),", 0))

# o bloco acima foi inserido antes de "Filtros" (que fica depois da seção 3); move para antes da seção 3
bloco_ini = s.index("    ('h2', 'Alternativa sem conta de desenvolvedor: App do Clinsis'),")
bloco_fim = s.index("    ('h2', 'Filtros: quando não enviar o lembrete'),")
bloco = s[bloco_ini:bloco_fim]
s = s[:bloco_ini] + s[bloco_fim:]
s = s.replace("    ('h2', '3. Configuração no ClinSis'),", bloco + "    ('h2', '3. Configuração no ClinSis'),", 1)

# --- seção 3: campos
trocar("""        ['WABA ID / Phone Number ID / Número de exibição', 'Dados anotados na Meta (passo 4). O número de exibição é o telefone que o paciente vê.'],""",
       """        ['App da Meta', '<b>App próprio da clínica</b> (padrão) ou <b>App do Clinsis</b> (veja a alternativa sem conta de desenvolvedor).'],
        ['WABA ID / Phone Number ID / Número de exibição', 'Dados anotados na Meta (passo 4). O número de exibição é o telefone que o paciente vê.'],""")
trocar("""    ('p', 'Depois de preencher, clique em <b>Testar conexão</b> para conferir se a Meta aceita os dados e em <b>Salvar configuração</b>.'),""",
       """    ('p', 'Depois de preencher, clique em <b>Testar conexão</b> para conferir se a Meta aceita os dados e em <b>Salvar configuração</b>. '
          'Os botões <b>Verificar conexão</b>, <b>Verificar webhook</b> e <b>Inscrever webhook</b> conferem e ligam o retorno de entrega e leitura. '
          'Se o WABA ID informado já estiver em uso por outra empresa no ClinSis, o sistema avisa ao salvar e pergunta se você quer <b>continuar</b> ou <b>cancelar</b>.'),""")
trocar("""    ('img', '05-meta-filtros.png', 'Filtros do lembrete: cada quadro abre a lista de valores que devem ser ignorados.'),\n""", "")
trocar("""'plano, cooparticipativo, especialidades, tipos de marcação, método e programa. Um agendamento que combine com qualquer valor marcado não gera lembrete.'),""",
       """'plano, cooparticipativo, especialidades, tipos de marcação, método e programa (os quadros na própria tela de Configuração). Um agendamento que combine com qualquer valor marcado não gera lembrete.'),""")
trocar("""'Só entram pacientes com WhatsApp autorizado e que não sejam barrados pelos filtros acima.""",
       """'Só entram pacientes autorizados, com <b>Celular 1</b> válido, e que não sejam barrados pelos filtros acima. Quando há pacientes com celular inválido, o sistema avisa os administradores pelo sino e por e-mail.""")

# --- seção 4: novo template e exclusão
trocar("""    ('h2', '5. Consentimento do paciente'),""", """    ('h2', 'Criar um template pelo sistema'),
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

    ('h2', '5. Consentimento do paciente'),""")

# --- seção 5: opt-out
a = s.index("    ('p', 'O sistema só envia a quem <b>autorizou</b>.")
b = s.index("    ('p', 'Na lista de pacientes, a coluna com o ícone do WhatsApp")
s = s[:a] + """    ('p', 'O consentimento funciona por <b>exclusão (opt-out)</b>: o paciente é considerado <b>autorizado</b> até pedir para não receber. No cadastro do paciente, em <b>Dados principais</b>, logo abaixo dos telefones, '
          'marque <b>Não autorizo receber lembretes e confirmações por WhatsApp</b> quando ele recusar; um selo ao lado mostra a situação (Autorizado ou não). O envio usa o <b>Celular 1</b> do cadastro, '
          'que precisa ser um número válido: o antigo campo "Celular para WhatsApp" deixou de existir.'),
    ('img', '11b-paciente-consentimento.png', 'Cadastro do paciente: a opção "Não autorizo receber lembretes e confirmações por WhatsApp" e o selo de situação, abaixo do Celular 1.'),
""" + s[b:]
trocar("""    ('aviso', 'Registre a autorização somente quando o paciente ou responsável consentir de fato (por exemplo, no termo de atendimento). '
              'É uma exigência da LGPD e das regras do WhatsApp.'),""",
       """    ('aviso', 'Respeite sempre o pedido do paciente: quem não quiser receber deve ficar com a opção <b>Não autorizo</b> marcada. '
              'No <b>marketing</b>, o contato que responde <b>sair</b> é tratado como sem autorização e deixa de receber as campanhas. Registre os termos de consentimento da clínica conforme a LGPD e as regras do WhatsApp.'),""")

# --- seção 7: disparos e respostas
trocar("""    ('p', 'Mostra um disparo por dia com início, término, total de pacientes, enviadas, falhas, respostas e a situação. '
          'Use o filtro de período (por exemplo, últimos 30 dias) e o botão de atualizar.'),
    ('img', '08-meta-disparos.png', 'Disparos: resumo diário do envio automático.'),""",
       """    ('p', 'A aba traz <b>Disparos e planejamentos</b>: um disparo por dia de lembrete, e também as campanhas de marketing e os envios agendados para o futuro, com início, término, total de pacientes, enviadas, falhas, respostas e a situação. '
          'O filtro de período vai de <b>Últimos 7 dias</b> a <b>Todos</b>, e há <b>Próximos 30 dias</b> para ver o que está agendado. Ao abrir uma linha aparece o detalhe (pacientes autorizados, sem autorização, mensagens na fila, presenças confirmadas, ausências informadas, sem resposta) e o registro de informações, avisos e erros. '
          'Em um disparo agendado, <b>Alterar data e hora</b> fica disponível até 10 minutos antes do envio e <b>Excluir agendamento</b> até 5 minutos antes; a nova data precisa ter pelo menos 25 minutos de antecedência.'),
    ('img', '08-meta-disparos.png', 'Disparos e planejamentos: resumo de cada envio, com filtro de período.'),""")
trocar("""    ('p', 'Na Agenda, o botão <b>Respostas WhatsApp</b> (no celular, em <b>Mais</b>; também na tela de Pacientes do dia do profissional) abre a janela '""",
       """    ('p', 'Na Agenda, uma faixa <b>Respostas</b> logo acima da lista mostra o resumo de hoje e de amanhã (ou "Nenhum lembrete enviado para este dia"), com o botão <b>Detalhes</b>. '
          'Também aparece nas telas de agenda do profissional. O botão <b>Respostas WhatsApp</b> (em <b>Mais opções</b>, no celular em <b>Mais</b>) abre a janela '""")
trocar("""    ('img', '12-agenda-respostas-whatsapp.png', 'Respostas dos pacientes: abas Ontem, Hoje e Amanhã, contadores e lista por horário (aqui sem mensagens no dia).'),""",
       """    ('img', '12a-agenda-botoes.png', 'Agenda: a faixa Respostas, acima da lista, resume os lembretes do dia.'),
    ('img', '12-agenda-respostas-whatsapp.png', 'Respostas dos pacientes: abas Ontem, Hoje e Amanhã, contadores e lista por horário, com a resposta de cada paciente.'),""")

# --- novos capítulos antes de "Efetividade"
trocar("""    ('h2', 'Efetividade do aviso e dia sem expediente'),""", """    ('h2', '8. Marketing pelo WhatsApp'),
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

    ('h2', 'Efetividade do aviso e dia sem expediente'),""")

# --- erros comuns e boas práticas
trocar("""        ['Entrega e leitura não atualizam', 'Webhook não configurado na Meta.', 'Refaça o passo 7 e confirme a chave de verificação.'],""",
       """        ['Entrega e leitura não atualizam', 'Webhook não configurado na Meta.', 'Refaça o passo 7 (ou use Verificar webhook e Inscrever webhook) e confirme a chave de verificação.'],
        ['Contato do marketing aparece como SEM_OPT_IN', 'O opt-in não foi informado no arquivo ou não há autorização ativa para esse número.', 'Confira a coluna opt_in_marketing e o cadastro do paciente; só contatos autorizados recebem.'],
        ['Não consigo avançar na etapa 2 do marketing', 'O template exige mídia ou link e eles não foram informados, ou a data é muito próxima.', 'Anexe a mídia, informe a URL HTTPS e escolha uma data com mais de 25 minutos de antecedência.'],
        ['Ausente elegível não aparece na busca', 'A sessão não está marcada como AUSENTE (justificada e sem marcação ficam de fora) ou o celular é inválido.', 'Confira a marcação da sessão na Agenda e o Celular 1 do paciente.'],""")
trocar("""        ['Respeite a autorização do paciente', 'Quem pedir para não receber deve ter a marca removida do cadastro.'],""",
       """        ['Respeite a autorização do paciente', 'Quem pedir para não receber deve ficar com a opção "Não autorizo" marcada no cadastro.'],
        ['Use marketing com parcimônia', 'Só contatos com opt-in e template de marketing aprovado; envie em horário comercial e evite repetir campanhas em curto prazo.'],""")

open(p, 'w', encoding='utf8').write(s)
print('doc.py atualizado')
