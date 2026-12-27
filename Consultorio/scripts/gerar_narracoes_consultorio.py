# -*- coding: utf-8 -*-
"""Gera, para as 3 rotinas do manual de consultório (CLI-000101), a pasta com scripts/screenshots e o narracoes.json.
Rode: python gerar_narracoes_consultorio.py   (as telas vêm de Consultorio/scripts/screenshots, geradas por capture_nova_agenda.js, capture.js e capture_medico.js)."""
import json
import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)          # Documentacao-Entrega/Consultorio
TELAS = os.path.join(BASE, "screenshots")

ROTINAS = {
    "1-Preparar-a-Agenda": [
        ("01-lista-agendas.png",
         "Este treinamento mostra como preparar a agenda do mês no ClinSis, para consultórios. Em Agenda, no menu, ficam "
         "os meses já criados, e o mês atual aparece com o selo Atual. Há dois jeitos de abrir um mês. O mais rápido é o "
         "aviso no alto da tela, que aparece quando falta o mês atual ou o próximo: clique em Criar agenda, e o sistema já "
         "grava os horários de todos os profissionais, repetindo os dias da semana do mês anterior. Se você quer conferir "
         "antes de gravar, clique em Novo."),
        ("02-nova-agenda.png",
         "Em Novo, escolha o mês e o ano. A opção Sugerir os horários de uma agenda anterior já vem marcada, com a agenda "
         "que servirá de base. Os pacientes não são copiados. Clique em Salvar. Se o mês não for o atual, o sistema pede "
         "a sua confirmação."),
        ("03-sugestao.png",
         "O sistema cria a agenda e abre a tela de horários já preenchida. Cada dia da semana recebe os horários que tinha "
         "na agenda anterior. Os feriados e as ausências do profissional ficam de fora. À esquerda, o calendário mostra os "
         "dias marcados. À direita, os horários aparecem com a borda tracejada. Atenção: isto é só uma sugestão. Nada foi "
         "salvo ainda."),
        ("04-ajustar.png",
         "Ajuste o que precisar. Clique em um horário tracejado para tirá-lo: ele fica riscado e não será gravado. Se você "
         "se enganou, clique de novo e ele volta. No calendário, clique em um dia para marcar ou desmarcar. Mais abaixo, "
         "você escolhe os horários de cada dia. Quando terminar, clique em Revisar antes de gravar."),
        ("05-previa.png",
         "Confira o resumo, com a quantidade de dias e de horários novos. Para mudar alguma coisa, clique em Voltar e "
         "editar. Se estiver tudo certo, clique em Confirmar e gravar."),
        ("06-gravado.png",
         "Pronto: os horários foram gravados, e o número embaixo de cada dia mostra quantos horários ele tem. Se o "
         "consultório tem mais de um profissional, escolha o próximo no alto da tela e repita. Para voltar a esta tela "
         "depois, vá em Agenda e, em Mais ações, ao lado do mês, abra Horários. Para marcar as consultas, clique em "
         "Agendamento."),
    ],
    "2-Agendar-e-Marcar-Presenca": [
        ("03-agenda-grade.png",
         "Este treinamento mostra como agendar uma consulta e marcar a presença do paciente. Em Agenda, clique em Acessar "
         "no mês. A grade lista os horários de todos os profissionais, e o botão verde com o sinal de mais marca os "
         "horários vagos."),
        ("04-buscar-paciente.png",
         "Clique no sinal de mais do horário que você quer. A janela mostra o profissional, o dia e a hora. Digite o nome "
         "do paciente e clique na lupa. Depois, clique no nome do paciente, na lista, para selecioná-lo."),
        ("05-dados-agendamento.png",
         "O campo Particular já vem preenchido com Sim quando a clínica não tem operadora cadastrada, e não precisa ser "
         "alterado. Se a clínica atende convênio, informe se o atendimento é particular. Depois, escolha a forma de "
         "atendimento, a especialidade e o tipo de marcação, e clique em Salvar."),
        ("06-agendado.png",
         "O paciente aparece na linha do horário, com o profissional, a especialidade e o celular. Se precisar marcar outro paciente no mesmo horário, use Encaixar outro paciente, nas Opções da linha. O sistema avisa que o horário já está ocupado e pede a sua confirmação."),
        ("07-presenca.png",
         "No dia da consulta, clique nas Opções da linha e escolha Presença. Em Situação, escolha Presente e salve."),
        ("08-presente.png",
         "A presença fica registrada na coluna Presença da agenda. Agora o atendimento está pronto para receber o "
         "pagamento."),
    ],
    "3-Receber-o-Pagamento": [
        ("09-menu-opcoes.png",
         "Este treinamento mostra como receber o pagamento da consulta. Na recepção, clique nas Opções da linha do "
         "atendimento e escolha Receber. Essa opção aparece somente em atendimento particular."),
        ("10-receber-preenchido.png",
         "Confira o paciente, a data e o valor. Escolha o plano de contas, o centro de custo e a forma de pagamento, e "
         "confirme a conta financeira. Em seguida, clique em Receber."),
        ("11-recebido.png",
         "O sistema confirma que o recebimento foi registrado, e o botão Recibo permite emitir o recibo para o paciente."),
        ("12-pacientes-do-dia.png",
         "O médico também pode receber, sem usar a agenda. No menu, abra Pacientes do dia. A tela mostra somente "
         "os pacientes dele no dia. Para isso, ele precisa da permissão para receber atendimento particular pela agenda, "
         "e o módulo Receituário precisa estar ligado."),
        ("13-medico-receber.png",
         "Clique em Receber, na linha do paciente, escolha o plano de contas, o centro de custo e a forma de pagamento, e "
         "confirme."),
        ("15-medico-pago.png",
         "Depois de recebido, o paciente fica com o selo Pago na lista."),
    ],
}

import sys
for pasta, itens in ROTINAS.items():
    if len(sys.argv) > 1 and pasta not in sys.argv[1:]:
        continue  # sem argumento, regrava as três (os prints da 3 na pasta dela são mais novos que os daqui)
    destino = os.path.join(RAIZ, pasta, "scripts")
    shots = os.path.join(destino, "screenshots")
    os.makedirs(shots, exist_ok=True)
    os.makedirs(os.path.join(destino, "output", "audio"), exist_ok=True)
    for img, _ in itens:
        shutil.copy2(os.path.join(TELAS, img), os.path.join(shots, img))
    saida = [{"audio": f"{i:02d}.wav", "imagem": img, "texto": txt} for i, (img, txt) in enumerate(itens, 1)]
    with open(os.path.join(destino, "narracoes.json"), "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)
    print(pasta, len(saida), "trechos")
