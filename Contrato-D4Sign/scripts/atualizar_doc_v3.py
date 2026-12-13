# -*- coding: utf-8 -*-
"""Aplica no doc.py e no narracoes.json as mudanças do manual Contrato D4Sign v2.0 (dez/2026)."""
import json

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo, 1)


s = s.replace("VERSAO = '1.2'", "VERSAO = '2.0'").replace("DATA = '16/10/2026'", "DATA = '12/12/2026'")

# --- abas da configuração
trocar(""" ('aviso', 'A URL do webhook precisa ser""", """ ('p', 'A tela tem três abas. <b>Configuração</b> traz os dados acima. <b>Status</b> mostra a <b>Conexão</b> (botão <b>Testar conexão</b> e a data da última validação), a <b>Prontidão para ativação</b> (configuração, armazenamento, retenção da auditoria e ativação, com o botão Verificar) '
        'e o <b>Monitoramento automático</b> (situação, intervalo em minutos, quantos documentos foram processados e falhas). <b>Auditoria</b> lista as chamadas do webhook recebidas, com filtros por documento, datas, status HTTP (200 processado, 400 payload inválido, 401 HMAC inválido, 404 não encontrado, 429 limite excedido, 500 erro interno) e quantidade.'),
 ('img', '00-config-d4sign-status.png', 'Aba Status: conexão, prontidão para ativação e monitoramento automático. Os identificadores da conta ficam ocultos nas imagens.'),
 ('img', '00-config-d4sign-auditoria.png', 'Aba Auditoria: chamadas do webhook, com o resultado de cada uma.'),
 ('aviso', 'A URL do webhook precisa ser""")

# --- após o envio: WhatsApp e tela de aguardando
trocar("""('h2', 'Compartilhar o link de assinatura'),""", """('h2', 'Depois do envio: contrato aguardando assinaturas'),
 ('p', 'O contrato fica bloqueado, com o selo <b>Aguardando assinaturas</b> e um aviso azul: <b>"Próxima consulta automática em mm:ss (intervalo de 10 minutos)"</b>. O sistema consulta a D4Sign sozinho a cada 10 minutos para saber se alguém assinou, além do aviso por webhook. '
       'No rodapé ficam <b>Impressão do Contrato</b>, o botão de <b>sincronizar</b> (consulta na hora), o botão vermelho de <b>cancelar solicitação</b>, <b>Compartilhar assinatura</b> e <b>Fechar Contrato</b>, este desabilitado: o aviso amarelo lembra que a assinatura eletrônica é obrigatória antes do fechamento.'),
 ('img', '08-aguardando-assinaturas.png', 'Contrato aguardando assinaturas: consulta automática a cada 10 minutos e os botões de sincronizar, cancelar e compartilhar.'),
 ('p', '<b>Link também por WhatsApp.</b> Quando a clínica usa o WhatsApp Meta com um template da rotina <b>Link de assinatura de documento</b> (há um modelo pronto na criação de templates), o sistema <b>enfileira uma mensagem para o signatário logo após o e-mail da D4Sign</b>, com o link para assinar. Veja o manual do WhatsApp.'),

 ('h2', 'Compartilhar o link de assinatura'),""")

trocar("""'05-historico-assinatura.png', 'Contrato com a assinatura finalizada: a aba Histórico da assinatura lista cada evento recebido (aqui "Finalizado", capturado por sincronização). O alerta amarelo mostra que o fechamento automático falhou e o botão "Fechar Contrato" reprocessa.'""",
       """'05-historico-assinatura.png', 'Contrato com a assinatura finalizada e fechado: a aba Histórico da assinatura lista cada evento recebido (aqui "Finalizado", capturado por sincronização), com a situação Processado.'""")
open(p, 'w', encoding='utf8').write(s)

n = json.load(open('narracoes.json', encoding='utf8'))
por = {i['audio']: i for i in n}
por['01.wav']['texto'] = ("Este manual complementa o de Contrato sem assinatura digital, cobrindo o que muda quando a clínica usa a D4Sign para "
                          "colher a assinatura eletronicamente. Antes de tudo, a integração precisa estar configurada em Tabelas Auxiliares, "
                          "D4Sign: token, cofre, ambiente e a URL do webhook. A aba Status mostra a conexão, a prontidão para ativação e o "
                          "monitoramento automático, e a aba Auditoria lista as chamadas do webhook recebidas.")
por['04.wav']['texto'] = ("Depois do envio, o contrato fica bloqueado, com o selo Aguardando assinaturas. Um aviso mostra a próxima consulta "
                          "automática: o sistema pergunta à D4Sign a cada dez minutos se alguém assinou. No rodapé ficam o botão de sincronizar, "
                          "que consulta na hora, o de cancelar a solicitação e o de compartilhar a assinatura. O botão Fechar Contrato só "
                          "libera depois da assinatura.")
whats = {"audio": "08.wav", "imagem": "08-aguardando-assinaturas.png",
         "texto": ("O link de assinatura também pode ir por WhatsApp. Quando a clínica usa o WhatsApp Meta com um template de link de "
                   "assinatura de documento, o sistema enfileira uma mensagem para o signatário logo depois do e-mail da D4Sign. Além "
                   "disso, o botão Compartilhar assinatura abre a escolha entre enviar pelo WhatsApp ou copiar o link.")}
lista = list(n)
pos = [i['audio'] for i in lista].index('04.wav') + 1
lista = lista[:pos] + [whats] + lista[pos:]
saida = [{"audio": f"{i:02d}.wav", "imagem": it['imagem'], "texto": it['texto']} for i, it in enumerate(lista, 1)]
json.dump(saida, open('narracoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(saida), 'trechos')
