# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/_scripts-comuns"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "_scripts-comuns"))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = '2.0'
DATA = '26/12/2026'
TITULO = 'Contrato com Assinatura Digital (D4Sign)'
SUBTITULO = 'Envio para assinatura eletrônica, acompanhamento e fechamento automático'
VIDEO_NOME = "https://youtu.be/sHyju8s_TtU"
INTRO = 'Este manual complementa o de Contrato (sem assinatura digital), cobrindo o que muda quando a clínica usa a integração com a D4Sign para colher a assinatura do paciente eletronicamente, em vez de assinar manualmente no sistema. O ciclo de vida do contrato (Criado → Assinado → Fechado, com geração automática de Conta a Receber) continua o mesmo — o que muda é como a assinatura acontece: em vez de um clique interno, o paciente assina de verdade, remotamente, e o próprio sistema fecha o contrato sozinho assim que a assinatura é confirmada.'
RODAPE = ('Documento gerado por teste manual guiado (navegador automatizado) em ambiente local de '
          'homologação, clínica de testes "Homologação" (Clínica 1), usuário administrador de teste. '
          'Nenhum dado de produção foi acessado.')

blocks = [('aviso', 'Para o contrato poder ser fechado/enviado para assinatura, a clínica também precisa ter um Layout de Contrato ativo configurado (o modelo/template que vira o PDF enviado à D4Sign) — veja o manual separado "Layout de Contrato" para essa configuração.'),
 ('h2', 'Configuração prévia (feita uma vez pela equipe técnica)'),
 ('p', 'Antes de qualquer contrato poder ser enviado para assinatura, a integração precisa estar configurada em Configurações → D4Sign (rota /aux/d4sign): token de acesso da conta D4Sign, UUID do cofre onde os documentos são guardados, ambiente (Sandbox para testes ou Produção) e a URL pública do webhook — o endereço que a D4Sign chama de volta para avisar o ClinSis quando algo acontece com a assinatura (documento visualizado, assinado, finalizado, cancelado).'),
 ('img', '00-config-d4sign.png', 'Tela de Configuração D4Sign: no topo o resumo (Integração Ativa, Conexão Homologada, Ativação Pronta), abas Configuração/Status/Auditoria e, na aba Configuração, ambiente Sandbox/Produção, credenciais salvas (campos em branco mantêm o valor salvo), cofre de documentos e webhook.'),
 ('p', 'A tela tem três abas. <b>Configuração</b> traz os dados acima. <b>Status</b> mostra a <b>Conexão</b> (botão <b>Testar conexão</b> e a data da última validação), a <b>Prontidão para ativação</b> (configuração, armazenamento, retenção da auditoria e ativação, com o botão Verificar) '
        'e o <b>Monitoramento automático</b> (situação, intervalo em minutos, quantos documentos foram processados e falhas). <b>Auditoria</b> lista as chamadas do webhook recebidas, com filtros por documento, datas, status HTTP (200 processado, 400 payload inválido, 401 HMAC inválido, 404 não encontrado, 429 limite excedido, 500 erro interno) e quantidade.'),
 ('img', '00-config-d4sign-status.png', 'Aba Status: conexão, prontidão para ativação e monitoramento automático. Os identificadores da conta ficam ocultos nas imagens.'),
 ('img', '00-config-d4sign-auditoria.png', 'Aba Auditoria: chamadas do webhook, com o resultado de cada uma.'),
 ('aviso', 'A URL do webhook precisa ser um endereço público (HTTPS) que realmente chegue até a API do ClinSis. Em produção, é o domínio real do servidor; em ambiente de desenvolvimento, é comum usar um túnel temporário (ex.: Cloudflare Tunnel) apontando para a máquina local — só funciona enquanto esse túnel estiver rodando.'),
 ('h2', 'Enviando o contrato para assinatura eletrônica'),
 ('p', 'No topo do contrato salvo há a opção <b>Assinatura eletrônica (D4Sign)</b>: "Assinar pela D4Sign" (padrão da clínica) ou "Não assinar". Dispensar a assinatura exige liberação administrativa e é explicado no manual de Contrato. Com "Assinar pela D4Sign" selecionado, o contrato só pode ser fechado depois que a assinatura for concluída.'),
 ('p', 'Com o contrato criado, serviços e condição de pagamento preenchidos (igual à versão sem D4Sign), em vez de marcar "assinado" manualmente, clique em "Enviar para assinatura". O sistema avisa que, após o envio, os dados do contrato ficam bloqueados — ele deixa de poder ser editado a partir daqui.'),
 ('img', '01-contrato-pronto-enviar-assinatura.png', 'Contrato pronto (serviços e acerto batendo): no topo a opção "Assinar pela D4Sign / Não assinar" e, no rodapé, o botão "Enviar para assinatura". O aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento.'),
 ('img', '02-confirmar-enviar-assinatura.png', 'Confirmação: "Deseja enviar este contrato para assinatura eletrônica? Após o envio, os dados ficarão bloqueados."'),
 ('p', 'Ao confirmar, o sistema, em sequência: gera o PDF do contrato, envia esse PDF para a D4Sign, cadastra o(s) signatário(s) e dispara o convite de assinatura por e-mail. O signatário é o responsável do contrato, se houver um cadastrado, ou o próprio paciente quando não há responsável — o e-mail usado é sempre o que está no cadastro da pessoa no ClinSis.'),
('h2', 'Depois do envio: contrato aguardando assinaturas'),
 ('p', 'O contrato fica bloqueado, com o selo <b>Aguardando assinaturas</b> e um aviso azul: <b>"Próxima consulta automática em mm:ss (intervalo de 10 minutos)"</b>. O sistema consulta a D4Sign sozinho a cada 10 minutos para saber se alguém assinou, além do aviso por webhook. '
       'No rodapé ficam <b>Impressão do Contrato</b>, o botão de <b>sincronizar</b> (consulta na hora), o botão vermelho de <b>cancelar solicitação</b>, <b>Compartilhar assinatura</b> e <b>Fechar Contrato</b>, este desabilitado: o aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento.'),
 ('img', '08-aguardando-assinaturas.png', 'Contrato aguardando assinaturas: consulta automática a cada 10 minutos e os botões de sincronizar, cancelar e compartilhar.'),
 ('p', '<b>Link também por WhatsApp.</b> Quando a clínica usa o WhatsApp Meta com um template da rotina <b>Link de assinatura de documento</b> (há um modelo pronto na criação de templates), o sistema <b>enfileira uma mensagem para o signatário logo após o e-mail da D4Sign</b>, com o link para assinar. Veja o manual do WhatsApp.'),

 ('h2', 'Compartilhar o link de assinatura'),
 ('p', 'Enquanto o contrato está <b>aguardando assinaturas</b>, aparece o botão verde <b>Compartilhar assinatura</b>. A janela pergunta como enviar o link ao signatário: <b>Enviar pelo WhatsApp</b> (abre a conversa com o link pronto) ou <b>Copiar link</b> (para mandar por outro meio).'),

 ('h2', 'Acompanhando a assinatura'),
 ('p', 'A assinatura em si acontece fora do ClinSis, na página da D4Sign — o paciente/responsável recebe o e-mail, abre o link, confere e assina o documento eletronicamente. Dentro do ClinSis, a aba "Histórico da assinatura" do contrato registra cada evento recebido (documento enviado, visualizado, assinado, finalizado), com data e situação (Processado/Pendente).'),
 ('img', '05-historico-assinatura.png', 'Contrato com a assinatura finalizada e fechado: a aba Histórico da assinatura lista cada evento recebido (aqui "Finalizado", capturado por sincronização), com a situação Processado.'),
 ('aviso', 'Normalmente, o ClinSis fica sabendo que a assinatura avançou automaticamente, via webhook: assim que a D4Sign confirma um evento, ela avisa o ClinSis na hora, sem precisar de nenhuma ação da equipe. Se por algum motivo esse aviso automático não chegar (problema de rede, webhook temporariamente fora do ar), existe o botão Sincronizar com a D4Sign (ícone circular) para consultar o status manualmente a qualquer momento — foi exatamente esse botão que capturou o "Finalizado" no exemplo acima.'),
 ('h2', 'Fechamento automático após a assinatura'),
 ('p', 'Assim que a assinatura é confirmada (via webhook ou via Sincronizar), o ClinSis marca o contrato como Assinado e tenta fechá-lo automaticamente — o mesmo processo do botão manual "Fechar Contrato": gera as parcelas em Contas a Receber e trava o contrato definitivamente. Tudo isso acontece sem qualquer clique da equipe.'),
 ('img', '04-contrato-fechado-automaticamente.png', 'Contrato com os selos "Assinatura finalizada" e "Contrato fechado", e o botão "PDF assinado", que baixa o documento assinado eletronicamente. Aparecem também Renovar e Não vai renovar.'),
 ('img', '06-conta-a-receber-gerada.png', 'Conferindo em Contas a Receber: a parcela gerada pelo fechamento automático deste contrato aparece normalmente, com Situação "Aberto" — igual à versão sem D4Sign.'),
 ('aviso', 'Se o fechamento automático falhar por algum motivo (ex.: parâmetro de Plano de Conta ou Centro de Custo do Contrato não configurado), o contrato fica assinado mas não fechado, e um alerta amarelo aparece na tela do próprio contrato explicando o motivo da falha — basta corrigir a causa e clicar em "Fechar Contrato" manualmente para reprocessar. Não existe hoje uma lista/relatório central de contratos com falha de fechamento; a conferência é feita contrato por contrato.'),
 ('h2', 'Cancelando uma solicitação de assinatura'),
 ('p', 'Enquanto a assinatura ainda não foi concluída, é possível clicar no ícone de cancelar solicitação (proibido, vermelho) para desistir do envio. O sistema cancela o documento na D4Sign e o contrato volta a ficar liberado para edição — os serviços e a condição de pagamento podem ser revisados e o contrato pode ser reenviado para assinatura depois. Se o documento já tiver sido finalizado (assinado por todos) no momento do cancelamento, o sistema não cancela — em vez disso, apenas atualiza o status para refletir que já foi assinado.')]

render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Contrato_D4Sign.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Contrato_D4Sign_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, 'Documentacao_Contrato_D4Sign.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
