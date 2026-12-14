# -*- coding: utf-8 -*-
"""Gera narracoes.json do vídeo "WhatsApp" v2.0 (dez/2026). Rode: python gerar_narracoes_v2.py"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))

itens = [
    ("00-painel-whatsapp.png",
     "O ClinSis avisa os pacientes por WhatsApp de várias formas. No envio manual, a recepção abre o WhatsApp com a mensagem "
     "pronta e envia com um clique. No envio automático, o sistema usa a API oficial da Meta para enviar o lembrete do dia "
     "seguinte, uma mensagem para quem faltou e, se a clínica quiser, campanhas de marketing. A configuração fica em Tabelas "
     "Auxiliares, WhatsApp Meta, e só o administrador acessa."),
    ("01-manual-lembretes-do-dia.png",
     "No envio manual, abra Enviar lembretes, escolha a data e veja os pacientes agendados com seus horários. Clique em Enviar "
     "e o WhatsApp abre com a mensagem pronta. O envio é feito por você e só é liberado para hoje e para amanhã. O texto da "
     "mensagem é definido em Definir mensagem."),
    ("03-meta-configuracao.png",
     "Para o envio automático, a clínica precisa de uma conta do WhatsApp Business na Meta, com um número comercial, forma de "
     "pagamento e um template aprovado. Na aba Configuração, o campo App da Meta define como ligar a conta. Com App próprio "
     "da clínica, que é o padrão, a clínica cria o aplicativo na Meta e informa o segredo dele. Com App do Clinsis, não é "
     "preciso criar conta de desenvolvedor: basta atribuir a conta do WhatsApp ao Clinsis como parceiro, com controle total, "
     "e informar o identificador da conta e o do número."),
    ("03-meta-configuracao.png",
     "No alto, um quadro mostra o que falta para ativar. Informe a conta da Meta e o token, ligue o lembrete de agendamento, "
     "escolha o horário de geração e o template. Use Testar conexão, Verificar conexão e Inscrever webhook, e depois Salvar "
     "configuração. Se o identificador da conta já estiver em uso por outra empresa no ClinSis, o sistema avisa e pergunta se "
     "você quer continuar ou cancelar."),
    ("04-meta-ver-texto.png",
     "O botão Ver texto mostra como o paciente recebe a mensagem, com o nome, a clínica, a data, os horários e o botão "
     "Confirmar meus horários. O texto aprovado pela Meta não pode ser alterado; para mudar, crie um novo template."),
    ("06-meta-simulacao.png",
     "Em Não enviar lembrete quando, marque os valores dos agendamentos que devem ser ignorados, como atendimento particular, "
     "plano, especialidade ou tipo de marcação. Antes de ligar, use Simular próximos envios: ele mostra quem receberia o "
     "lembrete e avisa quantos pacientes não receberão. A simulação não envia nada."),
    ("07-meta-templates.png",
     "Na aba Templates ficam os modelos da conta. Sincronize para trazer da Meta a situação atual. Só template aprovado envia, "
     "e o lembrete deve ser da categoria Utilidade. Na coluna Usar na rotina, vincule o template aprovado ao lembrete de "
     "agendamento, à mensagem após ausência, ao link de assinatura de documento ou ao marketing."),
    ("07b-novo-template.png",
     "Para criar um template, clique em Novo template. Há modelos prontos, como lembrete com confirmação, contato após "
     "ausência, link de assinatura e marketing simples: escolha um e ajuste. Informe nome, idioma, categoria, a rotina do "
     "sistema e o texto, com variáveis numeradas. Salvar rascunho guarda para terminar depois, e Enviar para aprovação manda "
     "o modelo para a análise da Meta."),
    ("07c-excluir-template.png",
     "O botão Excluir remove o template na Meta e no sistema. Antes, a janela mostra o que será afetado: se uma rotina usa "
     "esse template, ela é desvinculada e deixa de enviar até você escolher outro. Depois de excluído, a Meta pode impedir "
     "criar outro com o mesmo nome por um período. Como não dá para desfazer, é preciso marcar a confirmação antes de "
     "excluir definitivamente."),
    ("11b-paciente-consentimento.png",
     "O consentimento mudou: agora é por exclusão. O paciente é considerado autorizado até pedir para não receber. No "
     "cadastro, em Dados principais, marque Não autorizo receber lembretes e confirmações por WhatsApp quando ele recusar, e "
     "o selo ao lado mostra a situação. O envio usa o Celular 1 do cadastro, que precisa ser um número válido. Se houver "
     "pacientes com celular inválido, os administradores são avisados pelo sino e por e-mail."),
    ("10-pacientes-lista.png",
     "Na lista de pacientes, a coluna do WhatsApp mostra quem está autorizado e quem não está. Há também um filtro para "
     "separar os dois grupos."),
    ("08-meta-disparos.png",
     "O paciente recebe um botão que abre uma página de confirmação, onde marca, em cada horário, Vou comparecer ou Não "
     "poderei ir. Para acompanhar, veja a aba Disparos, que reúne os envios automáticos, as campanhas de marketing e os "
     "agendamentos futuros, com filtro de período. Ao abrir uma linha, você vê o detalhe. Em um disparo agendado, é possível "
     "alterar a data e a hora até dez minutos antes, ou excluir o agendamento até cinco minutos antes."),
    ("12a-agenda-botoes.png",
     "Na Agenda, uma faixa chamada Respostas, logo acima da lista, resume os lembretes de hoje e de amanhã, com o botão "
     "Detalhes. A mesma informação aparece na agenda do profissional."),
    ("12-agenda-respostas-whatsapp.png",
     "Ao abrir, você vê as respostas dos pacientes de ontem, hoje e amanhã, com confirmados, não vão e sem resposta, e a "
     "resposta de cada paciente por horário. Se uma mensagem falhar, a linha mostra o motivo em português e o botão "
     "Reenviar. O reenvio vale para hoje e amanhã, gera um link novo, e cada mensagem pode ser reenviada até três vezes."),
    ("09-meta-mensagens.png",
     "Em Mensagens, cada envio mostra o status: pendente, enviada, entregue, lida ou falha, e o motivo do erro. O erro 131042 "
     "indica problema de pagamento na conta da Meta, e o 131058 acontece ao usar o template de exemplo hello world. Corrija "
     "na Meta e tente novamente."),
    ("13c-marketing-importado.png",
     "A aba Marketing envia uma campanha, agendada, para contatos que autorizaram receber marketing. Na primeira etapa, "
     "baixe o modelo de planilha, preencha nome, WhatsApp e opt-in e importe o arquivo. O sistema mostra quantos contatos "
     "são elegíveis e quais ficaram de fora, com o motivo: sem opt-in registrado, sem autorização, número duplicado ou "
     "celular inválido. Quem responde sair deixa de receber."),
    ("13d-marketing-template.png",
     "Na segunda etapa, informe o nome da campanha e escolha um template de marketing aprovado. Se o template tem imagem no "
     "cabeçalho, a mídia da campanha é obrigatória, e se tem botão com link, informe o endereço. Escolha a data e a hora, "
     "com pelo menos vinte e cinco minutos de antecedência. Na terceira etapa, o resumo mostra as mensagens previstas e os "
     "bloqueados, e só os contatos elegíveis entram na fila ao agendar."),
    ("14-ausentes-manual.png",
     "A aba Ausentes envia uma mensagem de contato a quem faltou. Entram só os pacientes com a sessão marcada como Ausente na "
     "data escolhida; ausência justificada e sessão sem marcação ficam de fora. No envio manual, escolha a data, filtre por "
     "particular, plano e método e clique em Buscar ausentes. Marque os pacientes elegíveis e clique em Enviar selecionados. "
     "Antes, vincule um template de ausência."),
    ("14b-ausentes-automatico.png",
     "No envio automático, ative a programação, escolha o horário, se envia no mesmo dia ou no dia seguinte, o template e os "
     "filtros. A rotina envia uma mensagem por paciente e data de ausência. Use Simular para conferir e Salvar programação "
     "para gravar. A programação pode ficar desativada para usar só o envio manual."),
    ("09-meta-mensagens.png",
     "Como boas práticas, faça uma homologação com poucos pacientes antes de ligar para todos, guarde o token com segurança, "
     "monitore os disparos e respeite sempre a autorização do paciente. Use marketing com parcimônia. O envio manual continua "
     "disponível como alternativa."),
]

saida = [{"audio": f"{i:02d}.wav", "imagem": img, "texto": txt} for i, (img, txt) in enumerate(itens, 1)]
with open(os.path.join(BASE, "narracoes.json"), "w", encoding="utf-8") as f:
    json.dump(saida, f, ensure_ascii=False, indent=1)
print(len(saida), "trechos")
