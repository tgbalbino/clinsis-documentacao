# -*- coding: utf-8 -*-
"""Gera narracoes.json (texto de cada trecho do vídeo "Recebimento na Agenda")."""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))

itens = [
    ("08-selos.png",
     "Este treinamento mostra como receber um atendimento particular direto da Agenda do ClinSis. O paciente, ou o "
     "responsável, paga, o sistema gera o título no Contas a Receber já com a baixa, e a linha da agenda passa a mostrar "
     "o que já foi pago."),
    ("03-permissao.png",
     "Antes de começar, a permissão. O administrador já pode receber. Para os demais usuários, em Cadastros, Acessos, "
     "Permissões, adicione a permissão de receber atendimento particular pela agenda."),
    ("02-tab-cobranca.png",
     "O valor do atendimento vem da tabela de cobrança, em Tabelas Auxiliares. Vale primeiro o valor do profissional na "
     "especialidade e, se não houver, o valor da especialidade."),
    ("01-parametros.png",
     "Em Tabelas Auxiliares, Parâmetros, é possível deixar escolhidos o plano de contas, o centro de custo, a conta "
     "financeira e a forma de pagamento. Assim o recebimento fica muito mais rápido."),
    ("04-menu-receber.png",
     "Na Agenda, abra o menu de três pontos da linha e clique em Receber. A opção aparece somente nos atendimentos "
     "particulares."),
    ("05-janela-preenchida.png",
     "Marque as sessões que estão sendo pagas. O valor já vem preenchido e pode ser alterado. Confira quem está pagando, "
     "o paciente ou um responsável, a data, a forma de pagamento e a conta financeira. Depois clique em Receber."),
    ("06-recibo.png",
     "Recebimento gravado. O botão Recibo gera o comprovante em nome de quem pagou."),
    ("07-duas-formas-parcial.png",
     "Também é possível dividir o valor em duas formas de pagamento. Aqui, de sessenta e quatro reais, vinte são em "
     "dinheiro e trinta em Pix. A janela avisa que quatorze reais ficam em aberto no Contas a Receber."),
    ("08-selos.png",
     "Na linha da agenda aparece um selo ao lado do paciente. Pago, quando todas as sessões foram pagas. Pago um de "
     "quatro, quando só parte das sessões foi paga. E Parcial, quando falta pagar parte do valor."),
    ("09-sem-valor.png",
     "Quando não há valor cadastrado, a janela avisa. Digite o valor na sessão, ou cadastre na tabela de cobrança para "
     "que venha preenchido nas próximas vezes. Nesta tela aparece também o aviso de paciente com contrato ativo."),
    ("10-contas-a-receber.png",
     "No Contas a Receber, o título aparece em nome do paciente, com o documento começando pelas letras A G, baixado ou "
     "em aberto com o saldo que falta."),
    ("11-relatorio-recebimentos.png",
     "No relatório de Recebimentos, cada forma de pagamento aparece em uma linha."),
    ("12-historico.png",
     "Se recebeu errado, o estorno é feito no Contas a Receber. Abra o botão verde do título, vá em Histórico e Estornos "
     "e clique na lixeira vermelha."),
    ("13-motivo-estorno.png",
     "Informe o motivo, que é obrigatório, e confirme o cancelamento. O lançamento continua no histórico."),
    ("14-apos-estorno.png",
     "A linha da agenda passa a mostrar Em aberto. Você pode lançar a baixa correta no Contas a Receber ou, para receber "
     "de novo pela agenda, cancelar o documento, o que libera as sessões."),
]

with open(os.path.join(BASE, "narracoes.json"), "w", encoding="utf-8") as f:
    json.dump([{"audio": f"{i:02d}.wav", "imagem": img, "texto": t} for i, (img, t) in enumerate(itens, 1)],
              f, ensure_ascii=False, indent=1)
print(len(itens), "trechos")
