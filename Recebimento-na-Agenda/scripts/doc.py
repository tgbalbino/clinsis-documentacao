# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '_scripts-comuns'))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = '1.0'
DATA = '26/12/2026'
NOME = 'Recebimento_na_Agenda'
TITULO = "Recebimento na Agenda"
VIDEO_NOME = "https://youtu.be/qHvfqYF1ZMA"
SUBTITULO = "Como receber um atendimento particular direto da linha da agenda"
INTRO = ('Nos atendimentos <b>particulares</b>, o pagamento do paciente ou do responsável pode ser recebido na própria '
         '<b>Agenda</b>. O ClinSis gera o título no <b>Contas a Receber</b> já com a baixa, lança o valor na conta '
         'financeira e marca na linha da agenda o que já foi pago.')
RODAPE = ('Telas geradas em ambiente de homologação, com nomes, telefones e valores fictícios. '
          'Nenhum dado de produção foi acessado.')

blocks = [
    ('h2', 'Antes de começar'),
    ('p', '<b>Permissão.</b> O administrador já pode receber. Para os demais usuários, em <b>Cadastros → Acessos → Permissões</b> '
          'clique em <b>Adicionar</b> na linha <i>Permite receber atendimento particular pela agenda</i>. O usuário precisa '
          'reabrir a agenda para o botão aparecer.'),
    ('img', '03-permissao.png', 'Permissões do usuário: a linha do recebimento pela agenda.'),
    ('p', '<b>Valor do atendimento.</b> A janela já traz o valor cadastrado em <b>Configurações → Tab. Cobrança</b>. Vale primeiro o '
          'valor do profissional na especialidade e, se não houver, o da especialidade. Um valor cadastrado para o tipo de '
          'marcação tem prioridade sobre "Todos os tipos".'),
    ('img', '02-tab-cobranca.png', 'Tabela de valores para cobrança, por especialidade.'),
    ('p', '<b>Campos já preenchidos (opcional, recomendado).</b> Em <b>Configurações → Parâmetros</b> é possível definir o plano de '
          'contas, o centro de custo, a conta financeira e a forma de pagamento que já vêm escolhidos. Sem eles, o sistema '
          'usa os do Check-in, quando existirem, e o usuário escolhe o restante a cada recebimento.'),
    ('img', '01-parametros.png', 'Parâmetros do recebimento pela agenda.'),

    ('h2', 'Como receber'),
    ('p', 'Na <b>Agenda</b>, abra o menu de opções (três pontos) da linha e clique em <b>Receber</b>. A opção aparece apenas em '
          'atendimentos particulares.'),
    ('img', '04-menu-receber.png', 'Menu da linha da agenda com a opção Receber.'),
    ('p', 'Na janela, confira:'),
    ('tabelagen', ['Campo', 'Como preencher'],
     [['Sessões', 'Marque as sessões que estão sendo pagas; pode marcar várias. Se houver só uma sessão, ela já vem marcada. O valor de cada uma pode ser alterado.'],
      ['Quem está pagando', 'O próprio paciente ou um responsável cadastrado para ele.'],
      ['Data do recebimento', 'Vem com a data de hoje.'],
      ['Desconto', 'Aceito somente quando o pagamento quita o total.'],
      ['Plano de contas e centro de custo', 'Vêm preenchidos pelos parâmetros.'],
      ['Forma de pagamento, valor e conta financeira', 'O valor acompanha as sessões marcadas. A conta financeira é onde o dinheiro entra.']],
     [5, 12.5]),
    ('img', '05-janela-preenchida.png', 'Uma sessão marcada, com o valor e os demais campos preenchidos.'),
    ('p', 'Clique em <b>Receber</b>. Depois de gravar, o botão <b>Recibo</b> gera o comprovante em nome de quem pagou.'),
    ('img', '06-recibo.png', 'Recebimento gravado, com o botão Recibo.'),

    ('h2', 'Duas formas de pagamento e pagamento parcial'),
    ('p', 'Use <b>+ Outra forma de pagamento</b> para dividir o valor, por exemplo parte em dinheiro e parte em Pix. Se a soma for '
          'menor que o total, a janela mostra quanto <b>fica em aberto no Contas a Receber</b>. O restante é recebido depois '
          'por lá, em <b>Financeiro → Movimentos → Contas a Receber</b>.'),
    ('img', '07-duas-formas-parcial.png', 'R$ 64,00 em duas sessões: R$ 20,00 em dinheiro, R$ 30,00 em Pix e R$ 14,00 em aberto.'),

    ('h2', 'O que a linha da agenda mostra'),
    ('tabelagen', ['Selo', 'Significado'],
     [['Pago', 'Todas as sessões da linha estão pagas.'],
      ['Pago 1/4', 'Parte das sessões está paga (neste exemplo, 1 de 4).'],
      ['Parcial', 'Há recebimento, mas falta pagar parte do valor.'],
      ['Em aberto', 'O título existe, sem nenhum pagamento ativo (por exemplo, depois de um estorno).']],
     [4, 13.5]),
    ('img', '08-selos.png', 'Selos na linha da agenda, ao lado do nome do paciente.'),

    ('h2', 'Quando não há valor cadastrado'),
    ('p', 'Se não houver valor para o atendimento, a janela avisa. Digite o valor na sessão ou cadastre-o em '
          '<b>Configurações → Tab. Cobrança</b> para que venha preenchido nas próximas vezes.'),
    ('img', '09-sem-valor.png', 'Aviso de atendimento sem valor cadastrado (aqui também há o aviso de contrato ativo).'),

    ('h2', 'Como conferir'),
    ('p', 'Em <b>Financeiro → Movimentos → Contas a Receber</b>, o título aparece com o número de documento começado por '
          '<b>AG</b> (mês e ano), em nome do paciente, como <b>Baixada</b> ou <b>Aberto</b> com o saldo restante.'),
    ('img', '10-contas-a-receber.png', 'Os dois recebimentos no Contas a Receber.'),
    ('p', 'Em <b>Relatórios → Contas Receber - Recebimentos</b>, cada forma de pagamento aparece em uma linha.'),
    ('img', '11-relatorio-recebimentos.png', 'Relatório de Recebimentos.'),

    ('h2', 'Recebi errado: como estornar'),
    ('p', 'O estorno é feito no <b>Contas a Receber</b>: abra o botão verde <b>$</b> do título, vá em <b>Histórico / Estornos</b>, '
          'clique na lixeira vermelha e informe o motivo. O lançamento continua no histórico.'),
    ('img', '12-historico.png', 'Histórico de recebimentos do título.'),
    ('img', '13-motivo-estorno.png', 'O motivo do cancelamento é obrigatório.'),
    ('p', 'A linha da agenda passa a mostrar <b>Em aberto</b>. Para receber de novo o mesmo título, lance a baixa no Contas a '
          'Receber. Para voltar a receber pela agenda, cancele o documento (botão amarelo de alterar → <b>Cancelar documento</b>): '
          'as sessões ficam liberadas.'),
    ('img', '14-apos-estorno.png', 'Agenda depois do estorno.'),

    ('h2', 'Avisos e bloqueios'),
    ('tabelagen', ['Situação', 'O que acontece'],
     [['Atendimento não particular', 'A opção Receber não aparece.'],
      ['Especialidade cobrada por paciente', 'O recebimento pela agenda não é permitido.'],
      ['Paciente com contrato ativo', 'Aviso para conferir se o atendimento já não está no contrato.'],
      ['Sessão já recebida', 'Fica travada, sem poder ser marcada de novo.'],
      ['Valor pago maior que o total', 'O recebimento é recusado.']],
     [6, 11.5]),
]

render_pdf(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME, simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_md(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
render_pdf(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME, simples=True, intro_texto=INTRO)
