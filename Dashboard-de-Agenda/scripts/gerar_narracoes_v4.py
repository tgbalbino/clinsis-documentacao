# -*- coding: utf-8 -*-
"""Gera narracoes.json do vídeo "Dashboard de Agenda" v4.0 (dez/2026). Rode: python gerar_narracoes_v4.py"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))

itens = [
    ("N01-topo.png",
     "O Dashboard de Agenda reúne os principais números dos atendimentos do mês. Ele trabalha por competência mensal: "
     "escolha o mês, o ano e, se quiser, um método, e clique em Buscar. O mês inteiro é sempre considerado. Ver sessões "
     "abre a lista das sessões registradas, Relatório abre o relatório de agenda, e a borracha volta ao mês atual. Neste "
     "exemplo, a competência é setembro de dois mil e vinte e seis."),
    ("N01-topo.png",
     "No alto, dois cartões comparam o mês com o anterior: entradas e saídas de pacientes, pela data do registro, com a "
     "variação em relação ao mês anterior."),
    ("N13-entradas-pacientes.png",
     "Clique em um desses cartões para ver a evolução dos últimos seis meses, com gráfico e tabela de registros, "
     "pacientes e variação mês a mês."),
    ("N02-cards-e-taxas.png",
     "Atenção: o Dashboard só enxerga sessões que já têm uma data registrada, ou seja, marcadas como presente, ausente, "
     "ausência justificada ou remarcação. Sessões em branco não entram nas taxas. Os cards mostram as sessões registradas, "
     "as sessões passadas do mês, com e sem marcação, os pacientes, a taxa de presença e a taxa de absenteísmo. Passe o "
     "mouse sobre as taxas para ver a fórmula. Se poucas sessões do mês estiverem marcadas, um aviso amarelo alerta que as "
     "taxas podem não representar a clínica."),
    ("N03-quadro-marcacao.png",
     "O quadro Presença, ausência e sem marcação divide todas as sessões já passadas do mês da agenda em quatro cards que "
     "somam cem por cento: presentes, ausentes, ausências justificadas e sem marcação. Ele mostra quanto do mês já foi "
     "marcado pela equipe."),
    ("N04-previsto-mes.png",
     "O previsto no mês soma o mês inteiro: sessões previstas, sessões passadas sem marcação e desmarcações pelo paciente "
     "ou pelo profissional. Logo abaixo, o card de agendamentos semanais com quantidade de sessões diferente do esperado "
     "mostra quantos têm sessões a menos ou a mais que o mês, com o link Ver e ajustar."),
    ("N05-novos-antecedencia-ocupacao.png",
     "Pacientes novos são os que tiveram a primeira sessão registrada da história no mês, e recorrentes já tinham sessão "
     "antes. Dias de antecedência é a média entre a inclusão do agendamento e a sessão. A ocupação de horários divide os "
     "horários com paciente pelos horários disponíveis, e terapias de grupo no mesmo horário contam uma vez."),
    ("N05b-ocupacao-historico.png",
     "Clique no card de ocupação para ver a evolução dos últimos seis meses, com a variação em pontos percentuais em "
     "relação ao mês anterior e ao primeiro mês. Serve para saber se a agenda está enchendo ou esvaziando."),
    ("N06-graficos.png",
     "Os gráficos mostram a distribuição das sessões por situação e a evolução diária de presentes e ausentes no mês."),
    ("N07-evolucao-agenda.png",
     "O quadro Evolução de Presenças e Ausências por Agenda usa uma janela própria, dos últimos meses ou semanas, "
     "independente do mês escolhido. Escolha a periodicidade, quantos períodos mostrar, como agrupar e o indicador: taxa de "
     "presença ou de ausência. A tabela mostra a variação em pontos percentuais, e o asterisco marca o período em "
     "andamento. Clique em uma célula para ver as sessões."),
    ("N08-tabelas.png",
     "As tabelas resumem as sessões por profissional, especialidade, particular e convênio, operadora, método e programa."),
    ("N09-faixa-etaria-concorridos.png",
     "Mais abaixo, as sessões por faixa etária e os dias e horários mais concorridos."),
    ("N10-faturamento.png",
     "O quadro Faturamento por Convênio é o único que usa a data de recebimento da guia, e não a data da sessão. Mostra o "
     "valor faturado e o valor recebido por operadora, e o botão Apurar operadoras abre a apuração da competência."),
    ("N11-lista-presentes.png",
     "Qualquer número do painel pode ser aberto. Clique em um card, como presentes, e a lista mostra cada sessão com data, "
     "paciente, profissional, especialidade, operadora, status, inclusão e antecedência. O botão Exportar leva a lista para "
     "uma planilha. É assim que se confere cada número."),
    ("N12-ver-sessoes.png",
     "O botão Ver sessões lista todas as sessões registradas da competência. A coluna de antecedência permite conferir a "
     "média do card de dias de antecedência."),
]

saida = [{"audio": f"{i:02d}.wav", "imagem": img, "texto": txt} for i, (img, txt) in enumerate(itens, 1)]
with open(os.path.join(BASE, "narracoes.json"), "w", encoding="utf-8") as f:
    json.dump(saida, f, ensure_ascii=False, indent=1)
print(len(saida), "trechos")
