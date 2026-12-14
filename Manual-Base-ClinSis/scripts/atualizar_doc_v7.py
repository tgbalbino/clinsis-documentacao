# -*- coding: utf-8 -*-
"""Aplica no doc.py e no narracoes.json as mudanças do Manual Base v2.0 (dez/2026). Rode uma vez: python atualizar_doc_v7.py"""
import json
import re

p = 'doc.py'
s = open(p, encoding='utf8').read()


def trocar(antigo, novo):
    global s
    assert antigo in s, 'trecho não encontrado: ' + antigo[:80]
    s = s.replace(antigo, novo, 1)


s = re.sub(r"VERSAO = '[^']*'", "VERSAO = '2.0'", s, count=1)
s = re.sub(r"DATA = '[^']*'", "DATA = '12/12/2026'", s, count=1)

# --- Home: aviso de profissionais sem agenda
trocar("""    ('h2', 'Funcionalidades base (menu lateral)'),""", """    ('p', 'Ao abrir a Home, o administrador pode ver o aviso <b>Profissionais sem agenda</b>: "Existem N profissional(is) ativo(s) sem agenda nas últimas 2 agendas. Deseja visualizar a tela de inativação de profissionais?". '
          '<b>Sim, visualizar</b> abre a lista de profissionais para inativar quem não atende mais; <b>Não</b> fecha o aviso; e <b>Adiar aviso</b> o esconde pelo tempo escolhido (por exemplo, 1 hora).'),
    ('img', 'a01b-home-aviso-sem-agenda.png', 'Home com o aviso de profissionais ativos sem agenda nas últimas agendas, com as opções Sim, Não e Adiar aviso.'),

    ('h2', 'Funcionalidades base (menu lateral)'),""")

# --- Novo acesso (formulário único)
a = s.index("    ('h2', 'Criando um novo acesso'),")
b = s.index("    ('h2', 'Gerenciando um acesso existente'),")
s = s[:a] + """    ('h2', 'Criando um novo acesso'),
    ('p', 'Clique em <b>Novo</b>. O formulário <b>Novo acesso à clínica</b> é único, tanto para quem já tem usuário quanto para quem ainda não tem. Comece pelo <b>CPF</b> e clique na lupa: '
          'o sistema carrega ou completa os dados do usuário.'),
    ('img', 'c09b-acesso-novo.png', 'Novo acesso à clínica: CPF com busca, e-mail, nome, data de nascimento, perfil, perfil secundário, setor e Controla Caixa.'),
    ('tabelagen', ['Campo', 'Como preencher'], [
        ['CPF (obrigatório)', 'Informe e clique na lupa. Se a pessoa já tem usuário, os dados vêm preenchidos e o login existente passa a valer também para esta clínica. Se o login já existir em outro cadastro, o sistema avisa que o login está duplicado.'],
        ['E-mail, Nome e Data de nascimento (obrigatórios)', 'Dados do usuário. O e-mail é usado para os avisos do sistema, e a data de nascimento ajuda a confirmar a identidade.'],
        ['Perfil (obrigatório)', '<b>Recepção</b>, <b>Profissional</b> ou <b>Administrador</b>. Define o que a pessoa enxerga no menu.'],
        ['Perfil secundário', 'Opcional: um segundo perfil para quem exerce dois papéis. A pessoa alterna entre eles em Alterar Perfil, na Home.'],
        ['Setor', 'Setor da clínica a que a pessoa pertence (por exemplo, Recepção, Contabilidade). Em N/I o usuário fica sem setor.'],
        ['Controla Caixa (exige caixa aberto)', 'Quando ligada, o usuário só consegue lançar baixas com o caixa aberto.'],
    ], [5, 12.5]),
    ('aviso', 'Ao salvar, o usuário novo recebe a senha padrão do sistema e deve trocá-la. Usuários de perfil Profissional também podem ter o acesso liberado direto na lista de profissionais, pelo ícone azul da coluna Acesso.'),

""" + s[b:]

# --- Gerenciando: Editar
trocar("""        ['Editar', 'Altera <b>Perfil</b>, <b>Perfil Secundário</b>, <b>Setor</b> e liga/desliga <b>Controla Caixa</b> (exige caixa aberto para o usuário lançar baixas).'],""",
       """        ['Editar', 'Altera <b>Perfil</b>, <b>Perfil Secundário</b>, <b>Setor</b> e liga/desliga <b>Controla Caixa</b> (exige caixa aberto para o usuário lançar baixas). O CPF aparece mascarado.'],""")

# --- Novidades de novembro e dezembro
trocar("""    ('h2', 'Ferramentas da tela de agendamento'),""", """    ('h2', 'Novidades de novembro e dezembro de 2026'),
    ('tabelagen', ['Novidade', 'Como funciona'],
     [['Segurança do login', 'O administrador pode proteger o login com um <b>segundo fator</b>: código do aplicativo autenticador (<b>MFA/TOTP</b>, com a opção de confiar no aparelho) ou aviso pelo <b>Telegram</b> no login da Área do Administrador. Também é possível entrar direto com a <b>biometria ou chave de segurança do aparelho</b> (WebAuthn). A configuração é feita pela equipe do ClinSis.'],
      ['Termos e Consentimentos', 'Menu próprio e modelos em Tabelas Aux. → Modelos de Termos: a clínica cria termos, emite para pacientes e consulta o que foi assinado. O módulo é liberado por clínica.'],
      ['Atualização automática do sistema', 'O sistema percebe quando há uma versão nova do front, ao abrir, no login e com a aba aberta, e atualiza para você não ficar com tela antiga. O painel de versões mostra o que está em cada aparelho.'],
      ['Cadastro do paciente', 'Validação de <b>pacientes homônimos</b> no cadastro, calendário na data de nascimento, aba <b>Planos / Cobrança</b> com os planos vinculados ao paciente, e o indicador <b>Ativo</b> na lista de pacientes.'],
      ['Agenda: feriados e remoção de marcação', 'A agenda avisa <b>feriados pendentes</b> do mês. O administrador pode <b>remover a marcação</b> de uma sessão (presença, ausência ou justificada), com <b>motivo obrigatório</b> escolhido em Motivos, e o sistema guarda o registro do que havia antes.'],
      ['Divergências de sessão e Fechar mês', 'Tela para ajustar agendamentos com número de sessões diferente do mês e para <b>fechar o mês</b> marcando as sessões vazias como Ausente (com prévia, histórico e desfazer). Têm manual próprio.'],
      ['Logos da clínica', 'Em Clínica, a área <b>Imagens</b> (Gerenciar) guarda os logotipos usados nos relatórios, nas confirmações e na tela do sistema.'],
      ['Mais manuais', 'Marketing e mensagem para ausentes no WhatsApp, Dashboard de Agenda com competência mensal e Efetividade do aviso têm manuais próprios.']],
     [5, 13]),

    ('h2', 'Ferramentas da tela de agendamento'),""")

open(p, 'w', encoding='utf8').write(s)

# ---------------------------------------------------------------- narração
n = json.load(open('narracoes.json', encoding='utf8'))
por_audio = {i['audio']: i for i in n}

por_audio['07.wav']['texto'] = ("Para criar um acesso, clique em Novo. O formulário é único: informe o CPF e clique na lupa, e o sistema carrega ou "
                                "completa os dados do usuário. Preencha e-mail, nome, data de nascimento, o perfil, que pode ser recepção, "
                                "profissional ou administrador, um perfil secundário se a pessoa tiver dois papéis, e o setor. A chave Controla "
                                "Caixa exige caixa aberto para lançar baixas.")
por_audio['08.wav']['texto'] = ("Na lista de acessos, o botão Filtros localiza usuários por status, nome, perfil, perfil secundário e setor. No "
                                "primeiro acesso, o usuário vê uma mensagem de boas-vindas e uma apresentação do menu Documentação, e quem não "
                                "tem data de nascimento recebe um aviso opcional para preencher.")
por_audio['09.wav']['texto'] = ("No menu de cada usuário você edita o perfil e o setor, desativa, define permissões, bloqueia dias da semana ou "
                                "reseta a senha para o padrão. O CPF aparece mascarado.")

novo_home = {"audio": "00.wav", "imagem": "a01b-home-aviso-sem-agenda.png",
             "texto": ("Ao abrir a Home, o administrador pode ver o aviso Profissionais sem agenda, que lista profissionais ativos sem agenda nas "
                       "últimas agendas. Sim, visualizar abre a tela de inativação; Não fecha o aviso; e Adiar aviso o esconde por um tempo.")}
novo_final = {"audio": "99.wav", "imagem": "a01-home.png",
              "texto": ("Algumas novidades recentes. O login pode ter segundo fator, por aplicativo autenticador ou Telegram, e também biometria do "
                        "aparelho. Há o módulo de Termos e Consentimentos. O sistema se atualiza sozinho quando sai uma versão nova. No cadastro do "
                        "paciente, o sistema valida homônimos e mostra os planos vinculados. Na agenda, o administrador pode remover uma marcação, com "
                        "motivo obrigatório, e fechar o mês marcando as sessões vazias como ausente.")}

lista = [por_audio[a] for a in sorted(por_audio) if a != '23.wav']
lista = [lista[0], novo_home] + lista[1:] + [novo_final, por_audio['23.wav']]
saida = [{"audio": f"{i:02d}.wav", "imagem": it['imagem'], "texto": it['texto']} for i, it in enumerate(lista, 1)]
json.dump(saida, open('narracoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('doc.py e narracoes.json atualizados:', len(saida), 'trechos')
