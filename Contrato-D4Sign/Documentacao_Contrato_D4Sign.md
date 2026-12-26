# Contrato com Assinatura Digital (D4Sign)

_Envio para assinatura eletrônica, acompanhamento e fechamento automático_

Versão 2.0 — 26/12/2026

Este manual complementa o de Contrato (sem assinatura digital), cobrindo o que muda quando a clínica usa a integração com a D4Sign para colher a assinatura do paciente eletronicamente, em vez de assinar manualmente no sistema. O ciclo de vida do contrato (Criado → Assinado → Fechado, com geração automática de Conta a Receber) continua o mesmo — o que muda é como a assinatura acontece: em vez de um clique interno, o paciente assina de verdade, remotamente, e o próprio sistema fecha o contrato sozinho assim que a assinatura é confirmada.

Assista ao vídeo narrado desta rotina: [https://youtu.be/sHyju8s_TtU](https://youtu.be/sHyju8s_TtU)

---

> ⚠️ Para o contrato poder ser fechado/enviado para assinatura, a clínica também precisa ter um Layout de Contrato ativo configurado (o modelo/template que vira o PDF enviado à D4Sign) — veja o manual separado "Layout de Contrato" para essa configuração.

## Configuração prévia (feita uma vez pela equipe técnica)

Antes de qualquer contrato poder ser enviado para assinatura, a integração precisa estar configurada em Configurações → D4Sign (rota /aux/d4sign): token de acesso da conta D4Sign, UUID do cofre onde os documentos são guardados, ambiente (Sandbox para testes ou Produção) e a URL pública do webhook — o endereço que a D4Sign chama de volta para avisar o ClinSis quando algo acontece com a assinatura (documento visualizado, assinado, finalizado, cancelado).

![Tela de Configuração D4Sign: no topo o resumo (Integração Ativa, Conexão Homologada, Ativação Pronta), abas Configuração/Status/Auditoria e, na aba Configuração, ambiente Sandbox/Produção, credenciais salvas (campos em branco mantêm o valor salvo), cofre de documentos e webhook.](00-config-d4sign.png)

_Tela de Configuração D4Sign: no topo o resumo (Integração Ativa, Conexão Homologada, Ativação Pronta), abas Configuração/Status/Auditoria e, na aba Configuração, ambiente Sandbox/Produção, credenciais salvas (campos em branco mantêm o valor salvo), cofre de documentos e webhook._

A tela tem três abas. Configuração traz os dados acima. Status mostra a Conexão (botão Testar conexão e a data da última validação), a Prontidão para ativação (configuração, armazenamento, retenção da auditoria e ativação, com o botão Verificar) e o Monitoramento automático (situação, intervalo em minutos, quantos documentos foram processados e falhas). Auditoria lista as chamadas do webhook recebidas, com filtros por documento, datas, status HTTP (200 processado, 400 payload inválido, 401 HMAC inválido, 404 não encontrado, 429 limite excedido, 500 erro interno) e quantidade.

![Aba Status: conexão, prontidão para ativação e monitoramento automático. Os identificadores da conta ficam ocultos nas imagens.](00-config-d4sign-status.png)

_Aba Status: conexão, prontidão para ativação e monitoramento automático. Os identificadores da conta ficam ocultos nas imagens._

![Aba Auditoria: chamadas do webhook, com o resultado de cada uma.](00-config-d4sign-auditoria.png)

_Aba Auditoria: chamadas do webhook, com o resultado de cada uma._

> ⚠️ A URL do webhook precisa ser um endereço público (HTTPS) que realmente chegue até a API do ClinSis. Em produção, é o domínio real do servidor; em ambiente de desenvolvimento, é comum usar um túnel temporário (ex.: Cloudflare Tunnel) apontando para a máquina local — só funciona enquanto esse túnel estiver rodando.

## Enviando o contrato para assinatura eletrônica

No topo do contrato salvo há a opção Assinatura eletrônica (D4Sign): "Assinar pela D4Sign" (padrão da clínica) ou "Não assinar". Dispensar a assinatura exige liberação administrativa e é explicado no manual de Contrato. Com "Assinar pela D4Sign" selecionado, o contrato só pode ser fechado depois que a assinatura for concluída.

Com o contrato criado, serviços e condição de pagamento preenchidos (igual à versão sem D4Sign), em vez de marcar "assinado" manualmente, clique em "Enviar para assinatura". O sistema avisa que, após o envio, os dados do contrato ficam bloqueados — ele deixa de poder ser editado a partir daqui.

![Contrato pronto (serviços e acerto batendo): no topo a opção "Assinar pela D4Sign / Não assinar" e, no rodapé, o botão "Enviar para assinatura". O aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento.](01-contrato-pronto-enviar-assinatura.png)

_Contrato pronto (serviços e acerto batendo): no topo a opção "Assinar pela D4Sign / Não assinar" e, no rodapé, o botão "Enviar para assinatura". O aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento._

![Confirmação: "Deseja enviar este contrato para assinatura eletrônica? Após o envio, os dados ficarão bloqueados."](02-confirmar-enviar-assinatura.png)

_Confirmação: "Deseja enviar este contrato para assinatura eletrônica? Após o envio, os dados ficarão bloqueados."_

Ao confirmar, o sistema, em sequência: gera o PDF do contrato, envia esse PDF para a D4Sign, cadastra o(s) signatário(s) e dispara o convite de assinatura por e-mail. O signatário é o responsável do contrato, se houver um cadastrado, ou o próprio paciente quando não há responsável — o e-mail usado é sempre o que está no cadastro da pessoa no ClinSis.

## Depois do envio: contrato aguardando assinaturas

O contrato fica bloqueado, com o selo Aguardando assinaturas e um aviso azul: "Próxima consulta automática em mm:ss (intervalo de 10 minutos)". O sistema consulta a D4Sign sozinho a cada 10 minutos para saber se alguém assinou, além do aviso por webhook. No rodapé ficam Impressão do Contrato, o botão de sincronizar (consulta na hora), o botão vermelho de cancelar solicitação, Compartilhar assinatura e Fechar Contrato, este desabilitado: o aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento.

![Contrato aguardando assinaturas: consulta automática a cada 10 minutos e os botões de sincronizar, cancelar e compartilhar.](08-aguardando-assinaturas.png)

_Contrato aguardando assinaturas: consulta automática a cada 10 minutos e os botões de sincronizar, cancelar e compartilhar._

Link também por WhatsApp. Quando a clínica usa o WhatsApp Meta com um template da rotina Link de assinatura de documento (há um modelo pronto na criação de templates), o sistema enfileira uma mensagem para o signatário logo após o e-mail da D4Sign, com o link para assinar. Veja o manual do WhatsApp.

## Compartilhar o link de assinatura

Enquanto o contrato está aguardando assinaturas, aparece o botão verde Compartilhar assinatura. A janela pergunta como enviar o link ao signatário: Enviar pelo WhatsApp (abre a conversa com o link pronto) ou Copiar link (para mandar por outro meio).

## Acompanhando a assinatura

A assinatura em si acontece fora do ClinSis, na página da D4Sign — o paciente/responsável recebe o e-mail, abre o link, confere e assina o documento eletronicamente. Dentro do ClinSis, a aba "Histórico da assinatura" do contrato registra cada evento recebido (documento enviado, visualizado, assinado, finalizado), com data e situação (Processado/Pendente).

![Contrato com a assinatura finalizada e fechado: a aba Histórico da assinatura lista cada evento recebido (aqui "Finalizado", capturado por sincronização), com a situação Processado.](05-historico-assinatura.png)

_Contrato com a assinatura finalizada e fechado: a aba Histórico da assinatura lista cada evento recebido (aqui "Finalizado", capturado por sincronização), com a situação Processado._

> ⚠️ Normalmente, o ClinSis fica sabendo que a assinatura avançou automaticamente, via webhook: assim que a D4Sign confirma um evento, ela avisa o ClinSis na hora, sem precisar de nenhuma ação da equipe. Se por algum motivo esse aviso automático não chegar (problema de rede, webhook temporariamente fora do ar), existe o botão Sincronizar com a D4Sign (ícone circular) para consultar o status manualmente a qualquer momento — foi exatamente esse botão que capturou o "Finalizado" no exemplo acima.

## Fechamento automático após a assinatura

Assim que a assinatura é confirmada (via webhook ou via Sincronizar), o ClinSis marca o contrato como Assinado e tenta fechá-lo automaticamente — o mesmo processo do botão manual "Fechar Contrato": gera as parcelas em Contas a Receber e trava o contrato definitivamente. Tudo isso acontece sem qualquer clique da equipe.

![Contrato com os selos "Assinatura finalizada" e "Contrato fechado", e o botão "PDF assinado", que baixa o documento assinado eletronicamente. Aparecem também Renovar e Não vai renovar.](04-contrato-fechado-automaticamente.png)

_Contrato com os selos "Assinatura finalizada" e "Contrato fechado", e o botão "PDF assinado", que baixa o documento assinado eletronicamente. Aparecem também Renovar e Não vai renovar._

![Conferindo em Contas a Receber: a parcela gerada pelo fechamento automático deste contrato aparece normalmente, com Situação "Aberto" — igual à versão sem D4Sign.](06-conta-a-receber-gerada.png)

_Conferindo em Contas a Receber: a parcela gerada pelo fechamento automático deste contrato aparece normalmente, com Situação "Aberto" — igual à versão sem D4Sign._

> ⚠️ Se o fechamento automático falhar por algum motivo (ex.: parâmetro de Plano de Conta ou Centro de Custo do Contrato não configurado), o contrato fica assinado mas não fechado, e um alerta amarelo aparece na tela do próprio contrato explicando o motivo da falha — basta corrigir a causa e clicar em "Fechar Contrato" manualmente para reprocessar. Não existe hoje uma lista/relatório central de contratos com falha de fechamento; a conferência é feita contrato por contrato.

## Cancelando uma solicitação de assinatura

Enquanto a assinatura ainda não foi concluída, é possível clicar no ícone de cancelar solicitação (proibido, vermelho) para desistir do envio. O sistema cancela o documento na D4Sign e o contrato volta a ficar liberado para edição — os serviços e a condição de pagamento podem ser revisados e o contrato pode ser reenviado para assinatura depois. Se o documento já tiver sido finalizado (assinado por todos) no momento do cancelamento, o sistema não cancela — em vez disso, apenas atualiza o status para refletir que já foi assinado.
