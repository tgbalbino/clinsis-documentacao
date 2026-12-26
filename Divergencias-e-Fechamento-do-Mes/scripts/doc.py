# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '_scripts-comuns'))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = '1.0'
DATA = '26/12/2026'
NOME = 'Divergencias_e_Fechamento_do_Mes'
TITULO = "Divergências de Sessão e Fechar Mês da Agenda"
SUBTITULO = "Como acertar a quantidade de sessões de cada mês e como marcar como Ausente o que ficou em branco"
VIDEO_NOME = None
INTRO = ('Este manual explica duas telas da <b>Agenda</b> que ajudam a deixar o mês em ordem. A primeira, '
         '<b>Divergência Sessões</b>, mostra os agendamentos semanais cuja <b>quantidade de sessões</b> não bate com o que o mês '
         'realmente tem (um mês pode ter 4 segundas-feiras, outro 5) e permite ajustar de uma vez. A segunda, '
         '<b>Fechar mês</b>, serve para um <b>mês que já terminou</b>: ela marca como <b>Ausente</b> todas as sessões que '
         'ficaram <b>em branco</b>, com a data certa de cada uma, respeitando os <b>feriados</b> cadastrados. '
         'Os dois recursos ficam em <b>Agenda → Mais ações</b>, na linha de cada mês.')
RODAPE = ('Manual escrito a partir do funcionamento da tela publicada. Os números dos exemplos são ilustrativos.')

blocks = [
    ('h2', 'Onde encontrar'),
    ('p', 'Abra o menu <b>Agenda</b>. Na linha do mês, clique em <b>Mais ações</b>. Aparecem, entre outras, as opções '
          '<b>Divergência Sessões</b> e <b>Fechar mês</b>. As duas ficam disponíveis para os perfis de <b>atendimento</b> e '
          '<b>administrador</b>; o <b>profissional</b> não vê nem usa esses recursos.'),

    ('h2', 'Parte 1 — Divergência Sessões'),
    ('h2', 'O que é uma divergência'),
    ('p', 'Cada agendamento <b>semanal</b> (aquele que se repete por dia da semana) tem uma <b>quantidade de sessões</b>. '
          'Para um mês, a quantidade <b>esperada</b> é o número de vezes que aquele dia da semana acontece no mês — '
          'por exemplo, 5 segundas-feiras em outubro de 2026 — <b>menos os feriados cadastrados</b> que caem naquele dia da semana. '
          'Quando a quantidade do agendamento é diferente da esperada, ele aparece na lista de divergências.'),
    ('aviso', '<b>Por que isso acontece?</b> A agenda de um mês é criada copiando a do mês anterior, com a mesma quantidade de sessões. '
              'Se o mês anterior tinha 4 segundas e o novo tem 5, a diferença aparece sem ser um erro de cadastro. '
              'Agendamentos com <b>apenas 1 sessão</b> costumam ser marcações pontuais de propósito: confira antes de ajustar.'),

    ('h2', 'Aviso de feriados do mês'),
    ('p', 'No alto da tela, quando o mês tem feriados cadastrados em <b>Configurações → Feriados</b>, aparece um aviso azul listando '
          'cada um com a <b>data</b>, o <b>dia da semana</b> e o <b>nome</b> (por exemplo, "12/10 (Segunda) Nossa Senhora Aparecida"). '
          'As sessões esperadas já descontam esses dias: se há um feriado numa segunda-feira de um mês com 4 segundas, as '
          'segundas passam a esperar 3 sessões. Para o feriado valer, ele precisa estar cadastrado na clínica.'),

    ('h2', 'Como usar'),
    ('tabelagen', ['Passo', 'O que fazer'],
     [
         ['1', 'Em <b>Agenda → Mais ações</b>, na linha do mês, escolha <b>Divergência Sessões</b>.'],
         ['2', 'Leia o aviso de feriados (se houver) e a lista: <b>Profissional, Paciente, Dia, Hora, Sessões</b> (quantidade atual) e <b>Sessões Esperadas</b>.'],
         ['3', 'Para ajustar um agendamento, clique em <b>Ajustar</b> e confirme: a quantidade passa a ser a esperada.'],
         ['4', 'Para ajustar vários de uma vez, marque os agendamentos (ou a caixa do cabeçalho para marcar todos) e clique em <b>Ajustar Seleção</b>.'],
         ['5', 'Acompanhe a mensagem de resultado. A lista é recarregada e os agendamentos ajustados saem dela.'],
     ], [1.6, 15.9]),
    ('aviso', '<b>Ajuste em lote:</b> o sistema ajusta os agendamentos marcados em blocos, de forma rápida e sem esperas entre um e outro. '
              'Se, depois que você abriu a lista, <b>outra pessoa alterou</b> a quantidade de sessões de algum agendamento, ele <b>não é alterado</b> '
              'e o sistema avisa quantos ficaram de fora. Nesse caso, confira a lista atualizada e ajuste de novo, se for o caso.'),
    ('aviso', '<b>Atenção:</b> quando a quantidade esperada para um dia da semana fica em <b>zero</b> (por exemplo, o único domingo do mês é feriado), '
              'o agendamento não pode ser ajustado para 0 por esta tela; remova ou ajuste esse agendamento pela própria Agenda.'),

    ('h2', 'Parte 2 — Fechar mês da agenda'),
    ('h2', 'Para que serve'),
    ('p', 'Ao fim do mês, é comum sobrarem sessões <b>em branco</b>: ninguém marcou Presente nem Ausente. Isso atrapalha os relatórios e o Dashboard. '
          'O <b>Fechar mês</b> marca como <b>Ausente</b> todas essas sessões de uma vez, só nos agendamentos <b>semanais</b> de um <b>mês já encerrado</b>, '
          'e grava o histórico como se a marcação tivesse sido feita à mão.'),
    ('tabelagen', ['Regra', 'Como funciona'],
     [
         ['Só mês encerrado', 'A lista de agendas traz apenas meses que já terminaram. O mês corrente e os futuros não podem ser fechados.'],
         ['Só agendamentos semanais', 'Agendamentos marcados por data específica não são alterados.'],
         ['O que vira Ausente', 'Cada sessão que está <b>em branco</b> (mostrada como "Selecione", ou "****" nas agendas antigas).'],
         ['Data da ausência', 'A <b>data esperada da sessão</b> no mês: a Sessão 2 de uma segunda-feira recebe a data da 2ª segunda-feira do mês, e assim por diante.'],
         ['Feriado', 'Se a data esperada da sessão é um <b>feriado cadastrado</b>, a sessão <b>continua em branco</b> (inclusive feriado em sábado ou domingo).'],
         ['Sessão que não existe', 'Se o mês só tem 4 ocorrências do dia, a Sessão 5 não existe e não é marcada.'],
         ['O que não muda', 'Sessões já marcadas (Presente, Ausente, justificada, desmarcação, remarcação) não são tocadas.'],
         ['Registro', 'Cada sessão marcada gera o registro de log, igual à marcação manual, e o fechamento fica listado no histórico da tela.'],
     ], [4.0, 13.5]),

    ('h2', 'Passo a passo'),
    ('tabelagen', ['Passo', 'O que fazer'],
     [
         ['1', 'Em <b>Agenda → Mais ações</b>, na linha de um mês encerrado, escolha <b>Fechar mês</b> (ou abra a tela e escolha a agenda na lista <b>Agenda (meses encerrados)</b>).'],
         ['2', 'A tela mostra a <b>prévia</b>, sem gravar nada: <b>Sessões a marcar como Ausente</b>, <b>Agendamentos semanais</b> e quantas sessões <b>ficam em branco por feriado</b>.'],
         ['3', 'Confira as tabelas <b>Por profissional</b> e <b>Por dia da semana</b>, o aviso de <b>feriados do mês</b> e, se aparecer, o aviso de divergências de quantidade de sessões.'],
         ['4', 'Clique em <b>Marcar vazias como Ausente</b>. Uma janela mostra o número exato de sessões e agendamentos; confirme.'],
         ['5', 'O sistema marca tudo de uma vez e informa quantas sessões foram marcadas. A prévia é recalculada e o fechamento aparece em <b>Fechamentos desta agenda</b>.'],
     ], [1.6, 15.9]),
    ('aviso', '<b>Divergências de quantidade:</b> o fechamento usa a quantidade de sessões de cada agendamento <b>como ela está</b>. '
              'Se a tela avisar que há divergências no mês, vale ajustá-las antes em <b>Divergência Sessões</b>; mas isso não é obrigatório.'),

    ('h2', 'Desfazer um fechamento'),
    ('p', 'Em <b>Fechamentos desta agenda</b>, cada fechamento ativo tem o botão <b>Desfazer</b>. Ao confirmar, as sessões voltam para <b>em branco</b> e a '
          'data da ausência é apagada, <b>mas só das sessões que continuam como Ausente na mesma data</b>. Se alguém alterou uma sessão depois do fechamento '
          '(por exemplo, corrigiu para Presente), ela é mantida. O histórico passa a mostrar o fechamento como <b>Desfeito</b>, com a data e a quantidade de sessões revertidas. '
          'Um fechamento só pode ser desfeito uma vez.'),

    ('h2', 'Exemplo (ilustrativo)'),
    ('p', 'Agenda de <b>Setembro/2026</b> de uma clínica, com 23 agendamentos semanais. A prévia mostra <b>72 sessões a marcar como Ausente</b>. '
          'Setembro tem o feriado de <b>07/09 (segunda-feira)</b> cadastrado: as sessões de segunda que cairiam nesse dia não entram nas 72 e aparecem em '
          '<b>"Ficam em branco (feriado)"</b>. Depois de confirmar, as 72 sessões ficam como Ausente, cada uma com a data esperada, e o fechamento aparece no histórico. '
          'Se o resultado não for o esperado, o botão <b>Desfazer</b> volta tudo para em branco.'),

    ('h2', 'Cuidados antes de fechar um mês'),
    ('aviso', '<b>O Dashboard muda.</b> Todas as sessões em branco passam a ser Ausente: a <b>Taxa de Absenteísmo</b> e o percentual de <b>Ausentes</b> sobem de uma vez, '
              'e o percentual de <b>Sem marcação</b> do mês cai para perto de zero. Esse é o resultado esperado, mas avise quem acompanha os números.'),
    ('aviso', '<b>Comece por um mês pequeno</b> e confira a prévia antes de confirmar. Cadastre os <b>feriados</b> do mês em Configurações → Feriados <b>antes</b> de fechar: '
              'um feriado cadastrado depois do fechamento não corrige sozinho as sessões que já foram marcadas (use Desfazer e feche de novo).'),
    ('aviso', '<b>Quem pode:</b> apenas os perfis de atendimento e administrador. O profissional não consegue fechar nem desfazer.'),

    ('h2', 'Perguntas frequentes'),
    ('tabelagen', ['Pergunta', 'Resposta'],
     [
         ['Posso fechar o mês atual?', 'Não. Só meses que já terminaram. Para o mês em andamento, marque as sessões na própria Agenda.'],
         ['A sessão caiu num feriado que não está cadastrado. E agora?', 'Cadastre o feriado em Configurações → Feriados. Se já fechou, use Desfazer e feche de novo.'],
         ['Por que sobraram sessões em branco depois de fechar?', 'Eram de agendamentos marcados por data (não semanais), caíram em feriado ou foram marcadas depois do fechamento.'],
         ['O fechamento apaga marcações que já fiz?', 'Não. Só sessões em branco são marcadas. Presente, Ausente, justificada, desmarcações e remarcações ficam como estão.'],
         ['Quantas vezes posso fechar a mesma agenda?', 'Quantas quiser: se não há mais sessões em branco, o sistema avisa que não há nada a marcar.'],
     ], [6.0, 11.5]),
]

render_pdf(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_pdf(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, f'Documentacao_{NOME}.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
print('ok')
