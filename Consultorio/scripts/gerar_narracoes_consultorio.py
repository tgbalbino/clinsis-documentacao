# -*- coding: utf-8 -*-
"""Gera, para as 3 rotinas do manual de consultório (CLI-000101), a pasta com scripts/screenshots e o narracoes.json.
Rode: python gerar_narracoes_consultorio.py   (as telas vêm de Consultorio/scripts/screenshots, geradas por capture.js e capture_medico.js)."""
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
         "os meses já criados, e o mês atual aparece com o selo Atual. Quando falta o mês atual ou o próximo, o sistema "
         "avisa no alto da tela: clique em Criar agenda e ele copia os dias e horários do mês anterior. Se preferir, crie em Novo, "
         "escolhendo o mês e o ano. Para trabalhar em um mês, clique em Acessar."),
        ("02-horarios-profissional.png",
         "Depois, defina os horários de cada profissional. Em Mais ações, ao lado do mês, abra Horários. Escolha o "
         "profissional: o painel mostra quantos horários ele já tem. Marque a data e os horários da manhã, da tarde ou da "
         "noite, e clique em Incluir. Os horários já cadastrados aparecem do lado direito. Se o consultório tem mais de "
         "um profissional, repita para cada um. Pronto: a agenda do mês está preparada para receber consultas."),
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
         "Informe se o atendimento é particular, a forma de atendimento, a especialidade e o tipo de marcação, e clique em "
         "Salvar."),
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
         "O médico também pode receber, sem usar a agenda. Em Atendimento, abra Pacientes do dia. A tela mostra somente "
         "os pacientes dele no dia. Para isso, ele precisa da permissão para receber atendimento particular pela agenda, "
         "e o módulo Receituário precisa estar ligado."),
        ("13-medico-receber.png",
         "Clique em Receber, na linha do paciente, escolha o plano de contas, o centro de custo e a forma de pagamento, e "
         "confirme."),
        ("15-medico-pago.png",
         "Depois de recebido, o paciente fica com o selo Pago na lista."),
    ],
}

for pasta, itens in ROTINAS.items():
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
