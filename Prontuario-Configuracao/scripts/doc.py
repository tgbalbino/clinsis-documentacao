# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '_scripts-comuns'))
from doc_common import render_pdf, render_md

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = BASE
ENTREGA = os.path.join(BASE, "entrega")
os.makedirs(ENTREGA, exist_ok=True)

VERSAO = '2.0'
DATA = '26/12/2026'
TITULO = "Prontuário — Configuração"
SUBTITULO = "Tipos de prontuário, Alíneas e Textos padrão: o que são, como cadastrar e para que servem"
VIDEO_NOME = "https://youtu.be/UooiBIYoubQ"
INTRO = ('Antes de um profissional preencher um prontuário, a clínica precisa definir <b>quais tipos de prontuário existem</b> '
         '(Anamnese, Evolução, Relatório...) e <b>quais campos cada tipo tem</b> (as alíneas). Este manual explica essas duas '
         'configurações, feitas pelo administrador, e os <b>Textos padrão</b>, que cada profissional cria para agilizar o '
         'preenchimento. O uso do dia a dia (criar, preencher, finalizar) e a auditoria estão em manuais próprios.')
RODAPE = ('Documento gerado por teste manual guiado (navegador automatizado) em ambiente local de homologação, clínica de '
          'testes "Homologação" (Clínica 1), com usuário administrador e usuário profissional de teste. Nenhum dado de '
          'produção foi acessado. Os registros criados para o teste foram excluídos ao final.')

blocks = [
    ('h2', 'Visão geral: o que configurar e quem faz'),
    ('tabelagen', ['Configuração', 'Quem faz', 'Onde'],
     [
         ['Tipo de prontuário', 'Administrador', 'Configurações → Tipos de Prontuário'],
         ['Alíneas do tipo (os campos)', 'Administrador', 'Configurações → Alíneas do Prontuário'],
         ['Texto padrão', 'Cada profissional (são pessoais)', 'Menu Prontuário → Textos padrão (área do profissional)'],
     ], [5.0, 5.0, 7.5]),
    ('p', 'A ordem natural é: <b>1)</b> criar o Tipo, <b>2)</b> cadastrar as Alíneas dele, <b>3)</b> cada profissional cria '
          'seus Textos padrão. Só depois o profissional consegue criar e preencher prontuários daquele tipo. '
          'As telas só aparecem se o módulo Prontuário estiver ligado para a clínica.'),

    ('h2', '1. Tipos de prontuário'),
    ('p', 'Um <b>Tipo</b> é uma categoria de documento clínico. Exemplos da clínica de teste: Anamnese, Evolução diária, '
          'Rel. Acompanhamento Mensal, Declaração, Relatório técnico. Acesso: <b>Configurações → Tipos de Prontuário</b> (perfil administrador).'),
    ('img', '01-tipos.png', 'Lista de tipos da clínica: nome do tipo, se é visível na agenda e as ações (editar, Modelo, excluir).'),
    ('p', '<b>Novo:</b> informe o nome do tipo e, se quiser, a <b>Descrição/Instruções</b> (até 5.000 caracteres) e clique em Salvar. O tipo nasce sem nenhuma alínea, então ainda não '
          'serve para preencher: o próximo passo é cadastrar as alíneas.'),
    ('img', '02-tipo-novo.png', 'Novo tipo: nome e Descrição/Instruções (opcional).'),
    ('p', '<b>Editar</b> (botão amarelo): permite ajustar dois campos.'),
    ('tabelagen', ['Campo', 'Para que serve'], [
        ['Visível na agenda para preenchimento dos profissionais?', 'Quando marcado, o tipo aparece na lista de tipos da tela <b>Agenda resumida</b>, permitindo criar o prontuário direto a partir da agenda. Na lista de Tipos aparece como "Sim" ou "Não".'],
        ['Descrição/Instruções (opcional)', 'Orientações que o profissional deve consultar durante o preenchimento. O texto aparece num quadro <b>Descrição/Instruções</b> no alto do prontuário, em todas as alíneas (no celular, recolhido, com um botão para abrir). Use para lembrar regras, como o que não pode faltar no relatório.'],
    ], [6, 11.5]),
    ('img', '04-tipo-alterar.png', 'Editar tipo: "Visível na agenda" e Descrição/Instruções. Ao salvar, a tela mostra "Salvo!".'),
    ('aviso', 'O antigo campo <b>Dias</b> não existe mais na tela: ele era gravado no tipo, mas nenhuma tela usava esse número.'),
    ('p', '<b>Modelo</b> (botão azul ou verde): serve para anexar ao tipo um arquivo de modelo (por exemplo, um formulário em Word) '
          'que os profissionais podem baixar na tela Prontuário. O botão fica verde quando o tipo já tem modelo. '
          'O arquivo é guardado no armazenamento de arquivos da clínica (S3); nesta demonstração o envio não foi testado, pois o '
          'ambiente de teste não tem esse armazenamento configurado.'),
    ('p', '<b>Excluir</b> (botão vermelho): pede confirmação. <b>Não é possível excluir um tipo que já tenha prontuários</b> — o sistema '
          'avisa "Este tipo está vinculado a prontuário, não pode ser removido". Quando o tipo nunca foi usado, ele é excluído junto '
          'com suas alíneas, textos padrão, modelo e vínculos De-Para.'),
    ('img', '15-tipo-excluir.png', 'Confirmação ao excluir um tipo.'),
    ('aviso', '<b>Correção feita nesta documentação:</b> antes, excluir um tipo deixava suas alíneas "órfãs" no banco. Como o próximo tipo '
              'criado reaproveita o mesmo número interno, ele aparecia já com alíneas que ninguém cadastrou (foi assim que uma alínea '
              '"Descritiva" apareceu num tipo novo durante o teste). Agora a exclusão remove tudo junto. Para limpar registros órfãos '
              'antigos existe o script <b>139_Limpar_Orfaos_De_Prontuario_Tipo_Removido.sql</b>, que precisa ser executado no banco '
              'de cada ambiente.'),

    ('h2', '2. Alíneas'),
    ('p', 'A <b>Alínea</b> é cada campo (ou seção) do prontuário: "Queixa principal", "Conduta", "Resumo do atendimento"... '
          'O profissional preenche uma alínea por vez. Acesso: <b>Configurações → Alíneas do Prontuário</b> (administrador). A lista mostra as alíneas '
          'de todos os tipos, ou só as do tipo escolhido no filtro do topo.'),
    ('img', '07-alinea-nova.png', 'Nova alínea: escolha o tipo de prontuário, o tipo de campo e digite o nome da alínea.'),
    ('tabelagen', ['Tipo de campo', 'Como o profissional preenche'],
     [
         ['Texto', 'Caixa de texto livre (aceita os Textos padrão).'],
         ['Sim ou Não', 'Lista com as opções Sim/Não.'],
         ['Arquivo - Upload', 'Anexo de um arquivo (por exemplo, um laudo em PDF ou imagem).'],
         ['Marcação (lista de opções)', 'Lista de opções que o profissional marca: escolha única ou várias (veja abaixo). Só aparece nas clínicas liberadas.'],
     ], [5.0, 12.5]),
    ('p', 'Depois de Salvar, a janela <b>continua aberta</b> para você cadastrar várias alíneas seguidas; use Fechar ao terminar. '
          'O sistema não impede duas alíneas com o mesmo nome no mesmo tipo, então confira para não duplicar.'),
    ('img', '08-alineas-do-tipo.png', 'Filtrando pelo tipo, a lista mostra o tipo de campo e o nome de cada alínea, na ordem em que aparecerão para o profissional.'),
    ('p', '<b>Ordem:</b> quando um tipo específico está filtrado, aparecem as setas para subir e descer cada alínea. Depois de reordenar, '
          'clique em <b>Salvar</b> (botão amarelo) para gravar a nova ordem.'),
    ('img', '09-alineas-ordenar.png', 'Após mover uma alínea, aparece o botão Salvar para gravar a ordem.'),
    ('img', '10-alineas-ordem-salva.png', 'Ordem salva ("Salvo!"): "Conduta e orientações" passou a ser a primeira.'),
    ('p', '<b>Excluir uma alínea</b> (botão vermelho) pede confirmação. Se a clínica tiver a configuração auxiliar '
          '<b>BLOCK_ADD_PRONT</b> (bloqueio de novos lançamentos de prontuário), os botões <b>Novo</b> e <b>excluir</b> desta tela '
          'deixam de aparecer, e o cadastro de alíneas fica somente para consulta.'),
    ('img', '14-alinea-excluir.png', 'Confirmação ao excluir uma alínea.'),

    ('p', '<b>Ações de cada alínea.</b> Na linha de cada alínea ficam três botões: <b>Copiar</b> (cinza), <b>Editar</b> (azul) e <b>Excluir</b> (vermelho). '
          'Copiar abre a janela <b>Alínea - Copiar</b>, já preenchida com o tipo de campo e, na Marcação, com as opções; escolha o <b>tipo de prontuário</b> de destino (pode ser o mesmo ou outro), digite o <b>título</b> da nova alínea e clique em Salvar. '
          'Nada é gravado antes do Salvar. Serve para reaproveitar um campo, como "Queixa principal", em vários tipos.'),
    ('img', '07c-alinea-copiar.png', 'Copiar alínea: escolha o tipo de destino e dê um título novo.'),

    ('h2', '2.1 Alínea de Marcação (lista de opções)'),
    ('p', 'A alínea do tipo <b>Marcação</b> mostra ao profissional uma lista de opções para marcar, em vez de um texto livre. Serve para respostas padronizadas, '
          'como "Como o paciente chegou" ou "Queixas". O tipo vem <b>desligado</b>: o administrador do sistema libera por clínica, na <b>Área do Administrador</b> '
          '(cadastro da clínica, opção de Prontuário com marcação), e os usuários precisam sair e entrar de novo. Enquanto não for liberado, a opção '
          '<b>Marcação (lista de opções)</b> não aparece em <b>Tipo campo</b>; alíneas de marcação já criadas continuam funcionando.'),
    ('img', 'M05-modal-marcacao.png', 'Nova alínea de Marcação: formato de resposta, Obrigatória, Permitir "Outros" e as opções.'),
    ('tabelagen', ['Campo', 'Como funciona'],
     [
         ['Como o profissional vai responder', '<b>Uma opção</b> (escolha única: marcar outra troca a escolha) ou <b>Várias opções</b> (múltipla escolha).'],
         ['Obrigatória', 'O profissional precisa marcar ao menos uma opção para finalizar o prontuário.'],
         ['Permitir "Outros"', 'Acrescenta uma última opção em que o profissional digita um texto livre, <b>obrigatório</b> quando ela é marcada. Dá para trocar o nome da opção (padrão: Outros).'],
         ['Opções', 'Até 30 opções, de até 80 caracteres cada, com setas para mudar a ordem. Editar ou excluir uma opção <b>não altera</b> prontuários já preenchidos: a resposta gravada mantém o texto da época.'],
     ], [5.0, 12.5]),
    ('p', 'O botão <b>Pré-visualizar</b> (no rodapé da janela) mostra como o profissional verá a alínea, com dados fictícios. <b>Nada é gravado</b>.'),
    ('img', 'M06-preview-alinea.png', 'Pré-visualização da alínea: opções em cartões, selo Obrigatória e a opção Outros.'),
    ('p', 'Com um tipo filtrado, o botão <b>Pré-visualizar prontuário</b> (acima da lista) mostra <b>todas as alíneas do tipo em sequência</b>, ou <b>uma por vez</b>, '
          'para conferir o formulário completo antes de liberar para os profissionais.'),
    ('img', 'M08-preview-prontuario.png', 'Pré-visualização do prontuário completo: todas as alíneas em sequência.'),
    ('aviso', 'O tipo de campo <b>não pode ser alterado</b> depois que a alínea é criada. Se errou o tipo, crie outra alínea e exclua a antiga.'),

    ('h2', '2.2 Clonar um tipo de prontuário'),
    ('p', 'Para criar um tipo parecido com um que já existe, use o botão <b>Clonar</b> (ícone de cópia) na linha do tipo, em <b>Configurações → Tipos de Prontuário</b>. '
          'Informe o <b>nome do novo tipo</b> (até 30 caracteres) e confirme: o sistema copia as <b>alíneas</b>, as <b>opções de marcação</b> e os <b>textos padrão</b>. '
          '<b>Modelo para download e De-Para não são copiados</b>.'),
    ('img', 'M01-tipos-clonar.png', 'Lista de tipos: o botão cinza com o ícone de cópia clona o tipo.'),
    ('img', 'M02-clonar-modal.png', 'Janela Clonar: só o nome do novo tipo.'),
    ('img', 'M03-tipo-clonado.png', 'Tipo clonado ("Tipo clonado!"), já com as alíneas do original.'),

    ('h2', '2.3 Excluir ou renomear uma alínea que já tem respostas'),
    ('p', 'Excluir uma alínea que <b>já tem respostas</b> apenas a <b>desativa</b>: ela deixa de aparecer em prontuários novos e os já preenchidos continuam como estavam. '
          'Renomear o título de uma alínea <b>não altera os prontuários já finalizados</b>: ao finalizar, o sistema grava o título e a descrição das opções marcadas daquele momento.'),
    ('p', 'Para o profissional poder <b>cancelar</b> prontuários, a clínica precisa habilitar o parâmetro <b>ProntuarioCancelarProprio</b> (valor 1) em <b>Configurações → Parâmetros</b> e ter motivos em '
          '<b>Cancelamento de Prontuário</b> no cadastro de Motivos. Veja o manual de Uso do Prontuário.'),

    ('h2', '3. Textos padrão'),
    ('p', 'Um <b>Texto padrão</b> é um trecho pronto que o profissional insere numa alínea de texto com um clique, em vez de digitar '
          'tudo de novo. Cada profissional cria os seus, por tipo de prontuário. Acesso: <b>Prontuário → Textos padrão</b>, '
          'na área do profissional.'),
    ('img', '11-texto-padrao-novo.png', 'Novo texto padrão: tipo de prontuário, título (máximo 20 caracteres) e o texto.'),
    ('img', '12-texto-padrao-lista.png', 'Lista dos textos do profissional, com o título e os botões Visualizar/Alterar e excluir.'),
    ('tabela', [
        ('Prontuário tipo', 'Em quais prontuários este texto estará disponível. Não pode ser trocado depois de salvo.', 'ProntuarioTextoPadrao.IdProntuarioTipo'),
        ('Título', 'Nome curto que o profissional vê na lista ao inserir (máximo 20 caracteres).', 'ProntuarioTextoPadrao.Titulo'),
        ('Texto', 'O conteúdo que será inserido na alínea.', 'ProntuarioTextoPadrao.Texto'),
    ]),
    ('img', '13-texto-padrao-excluir.png', 'Confirmação ao excluir um texto padrão.'),

    ('h2', 'Itens ligados a esta configuração'),
    ('tabelagen', ['Item', 'O que é', 'Onde está'],
     [
         ['Relatório Compartilhado(Prontuários)', 'Define se um profissional vê o prontuário finalizado de outro.', 'Cadastro de Especialidades (manual próprio)'],
         ['De-Para de prontuário', 'Forma antiga de autorizar um profissional a ver prontuários de outro. Está oculta do menu e sendo substituída pelo Relatório Compartilhado.', 'Rota /prontuario/depara (não aparece no menu)'],
         ['Tags do prontuário', 'Rótulos por método de atendimento; ligadas por configuração da clínica (PRONTUARIO_TAGS).', 'Manuais "Uso do Prontuário" e "Auditoria de Prontuário"'],
     ], [5.0, 7.5, 5.0]),
    ('aviso', '<b>Resumo dos cuidados:</b> (1) crie primeiro o tipo e as alíneas; (2) evite excluir ou reordenar alíneas de um tipo já em uso, pois isso muda o formulário dos '
              'prontuários em andamento; (3) tipo com prontuários não pode ser excluído; (4) textos padrão são pessoais de cada profissional.'),
]

render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Prontuario_Configuracao.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=False, intro_texto=INTRO, rodape_texto=RODAPE)
render_pdf(blocks, os.path.join(ENTREGA, 'Documentacao_Prontuario_Configuracao_Simplificado.pdf'),
           TITULO, SUBTITULO, VERSAO, DATA, SHOTS, video_nome=VIDEO_NOME,
           simples=True, intro_texto=INTRO)
render_md(blocks, os.path.join(ENTREGA, 'Documentacao_Prontuario_Configuracao.md'),
          TITULO, SUBTITULO, VERSAO, DATA, video_nome=VIDEO_NOME, intro_texto=INTRO)
