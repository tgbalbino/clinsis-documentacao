# Prontuário — Configuração

Prepara o prontuário eletrônico antes do uso pelos profissionais: Tipos de prontuário (a estrutura de cada modelo), Alíneas (os campos de cada tipo) e Textos padrão (frases prontas para agilizar o preenchimento). Rotina feita pela administração, normalmente uma vez e depois ajustada conforme a necessidade.

## Documentação em PDF

- [📄 Manual em PDF](../assets/Prontuario-Configuracao/Documentacao_Prontuario_Configuracao_Simplificado.pdf)

## Vídeo narrado

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;"><iframe src="https://www.youtube.com/embed/zdvuSXefifs?rel=0" title="Vídeo narrado" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>

[Abrir no YouTube](https://youtu.be/zdvuSXefifs)

## Conteúdo completo do manual

---


_Tipos de prontuário, Alíneas e Textos padrão: o que são, como cadastrar e para que servem_

Versão 2.0 — 26/12/2026

Antes de um profissional preencher um prontuário, a clínica precisa definir quais tipos de prontuário existem (Anamnese, Evolução, Relatório...) e quais campos cada tipo tem (as alíneas). Este manual explica essas duas configurações, feitas pelo administrador, e os Textos padrão, que cada profissional cria para agilizar o preenchimento. O uso do dia a dia (criar, preencher, finalizar) e a auditoria estão em manuais próprios.


---

## Visão geral: o que configurar e quem faz

| Configuração | Quem faz | Onde |
|---|---|---|
| Tipo de prontuário | Administrador | Configurações → Tipos de Prontuário |
| Alíneas do tipo (os campos) | Administrador | Configurações → Alíneas do Prontuário |
| Texto padrão | Cada profissional (são pessoais) | Menu Prontuário → Textos padrão (área do profissional) |

A ordem natural é: 1) criar o Tipo, 2) cadastrar as Alíneas dele, 3) cada profissional cria seus Textos padrão. Só depois o profissional consegue criar e preencher prontuários daquele tipo. As telas só aparecem se o módulo Prontuário estiver ligado para a clínica.

## 1. Tipos de prontuário

Um Tipo é uma categoria de documento clínico. Exemplos da clínica de teste: Anamnese, Evolução diária, Rel. Acompanhamento Mensal, Declaração, Relatório técnico. Acesso: Configurações → Tipos de Prontuário (perfil administrador).


Novo: informe o nome do tipo e, se quiser, a Descrição/Instruções (até 5.000 caracteres) e clique em Salvar. O tipo nasce sem nenhuma alínea, então ainda não serve para preencher: o próximo passo é cadastrar as alíneas.


Editar (botão amarelo): permite ajustar dois campos.

| Campo | Para que serve |
|---|---|
| Visível na agenda para preenchimento dos profissionais? | Quando marcado, o tipo aparece na lista de tipos da tela Agenda resumida, permitindo criar o prontuário direto a partir da agenda. Na lista de Tipos aparece como "Sim" ou "Não". |
| Descrição/Instruções (opcional) | Orientações que o profissional deve consultar durante o preenchimento. O texto aparece num quadro Descrição/Instruções no alto do prontuário, em todas as alíneas (no celular, recolhido, com um botão para abrir). Use para lembrar regras, como o que não pode faltar no relatório. |


> ⚠️ O antigo campo Dias não existe mais na tela: ele era gravado no tipo, mas nenhuma tela usava esse número.

Modelo (botão azul ou verde): serve para anexar ao tipo um arquivo de modelo (por exemplo, um formulário em Word) que os profissionais podem baixar na tela Prontuário. O botão fica verde quando o tipo já tem modelo. O arquivo é guardado no armazenamento de arquivos da clínica (S3); nesta demonstração o envio não foi testado, pois o ambiente de teste não tem esse armazenamento configurado.

Excluir (botão vermelho): pede confirmação. Não é possível excluir um tipo que já tenha prontuários — o sistema avisa "Este tipo está vinculado a prontuário, não pode ser removido". Quando o tipo nunca foi usado, ele é excluído junto com suas alíneas, textos padrão, modelo e vínculos De-Para.



## 2. Alíneas

A Alínea é cada campo (ou seção) do prontuário: "Queixa principal", "Conduta", "Resumo do atendimento"... O profissional preenche uma alínea por vez. Acesso: Configurações → Alíneas do Prontuário (administrador). A lista mostra as alíneas de todos os tipos, ou só as do tipo escolhido no filtro do topo.


| Tipo de campo | Como o profissional preenche |
|---|---|
| Texto | Caixa de texto livre (aceita os Textos padrão). |
| Sim ou Não | Lista com as opções Sim/Não. |
| Arquivo - Upload | Anexo de um arquivo (por exemplo, um laudo em PDF ou imagem). |
| Marcação (lista de opções) | Lista de opções que o profissional marca: escolha única ou várias (veja abaixo). Só aparece nas clínicas liberadas. |

Depois de Salvar, a janela continua aberta para você cadastrar várias alíneas seguidas; use Fechar ao terminar. O sistema não impede duas alíneas com o mesmo nome no mesmo tipo, então confira para não duplicar.


Ordem: quando um tipo específico está filtrado, aparecem as setas para subir e descer cada alínea. Depois de reordenar, clique em Salvar (botão amarelo) para gravar a nova ordem.



Excluir uma alínea (botão vermelho) pede confirmação. Se a clínica tiver a configuração auxiliar BLOCK_ADD_PRONT (bloqueio de novos lançamentos de prontuário), os botões Novo e excluir desta tela deixam de aparecer, e o cadastro de alíneas fica somente para consulta.


Ações de cada alínea. Na linha de cada alínea ficam três botões: Copiar (cinza), Editar (azul) e Excluir (vermelho). Copiar abre a janela Alínea - Copiar, já preenchida com o tipo de campo e, na Marcação, com as opções; escolha o tipo de prontuário de destino (pode ser o mesmo ou outro), digite o título da nova alínea e clique em Salvar. Nada é gravado antes do Salvar. Serve para reaproveitar um campo, como "Queixa principal", em vários tipos.


## 2.1 Alínea de Marcação (lista de opções)

A alínea do tipo Marcação mostra ao profissional uma lista de opções para marcar, em vez de um texto livre. Serve para respostas padronizadas, como "Como o paciente chegou" ou "Queixas". O tipo vem desligado: o administrador do sistema libera por clínica, na Área do Administrador (cadastro da clínica, opção de Prontuário com marcação), e os usuários precisam sair e entrar de novo. Enquanto não for liberado, a opção Marcação (lista de opções) não aparece em Tipo campo; alíneas de marcação já criadas continuam funcionando.


| Campo | Como funciona |
|---|---|
| Como o profissional vai responder | Uma opção (escolha única: marcar outra troca a escolha) ou Várias opções (múltipla escolha). |
| Obrigatória | O profissional precisa marcar ao menos uma opção para finalizar o prontuário. |
| Permitir "Outros" | Acrescenta uma última opção em que o profissional digita um texto livre, obrigatório quando ela é marcada. Dá para trocar o nome da opção (padrão: Outros). |
| Opções | Até 30 opções, de até 80 caracteres cada, com setas para mudar a ordem. Editar ou excluir uma opção não altera prontuários já preenchidos: a resposta gravada mantém o texto da época. |

O botão Pré-visualizar (no rodapé da janela) mostra como o profissional verá a alínea, com dados fictícios. Nada é gravado.


Com um tipo filtrado, o botão Pré-visualizar prontuário (acima da lista) mostra todas as alíneas do tipo em sequência, ou uma por vez, para conferir o formulário completo antes de liberar para os profissionais.


> ⚠️ O tipo de campo não pode ser alterado depois que a alínea é criada. Se errou o tipo, crie outra alínea e exclua a antiga.

## 2.2 Clonar um tipo de prontuário

Para criar um tipo parecido com um que já existe, use o botão Clonar (ícone de cópia) na linha do tipo, em Configurações → Tipos de Prontuário. Informe o nome do novo tipo (até 30 caracteres) e confirme: o sistema copia as alíneas, as opções de marcação e os textos padrão. Modelo para download e De-Para não são copiados.




## 2.3 Excluir ou renomear uma alínea que já tem respostas

Excluir uma alínea que já tem respostas apenas a desativa: ela deixa de aparecer em prontuários novos e os já preenchidos continuam como estavam. Renomear o título de uma alínea não altera os prontuários já finalizados: ao finalizar, o sistema grava o título e a descrição das opções marcadas daquele momento.

Para o profissional poder cancelar prontuários, a clínica precisa habilitar o parâmetro ProntuarioCancelarProprio (valor 1) em Configurações → Parâmetros e ter motivos em Cancelamento de Prontuário no cadastro de Motivos. Veja o manual de Uso do Prontuário.

## 3. Textos padrão

Um Texto padrão é um trecho pronto que o profissional insere numa alínea de texto com um clique, em vez de digitar tudo de novo. Cada profissional cria os seus, por tipo de prontuário. Acesso: Prontuário → Textos padrão, na área do profissional.



| Campo / Label na tela | O que é / de onde vem |
|---|---|
| Prontuário tipo | Em quais prontuários este texto estará disponível. Não pode ser trocado depois de salvo. |
| Título | Nome curto que o profissional vê na lista ao inserir (máximo 20 caracteres). |
| Texto | O conteúdo que será inserido na alínea. |


## Itens ligados a esta configuração

| Item | O que é | Onde está |
|---|---|---|
| Relatório Compartilhado(Prontuários) | Define se um profissional vê o prontuário finalizado de outro. | Cadastro de Especialidades (manual próprio) |
| De-Para de prontuário | Forma antiga de autorizar um profissional a ver prontuários de outro. Está oculta do menu e sendo substituída pelo Relatório Compartilhado. | Rota /prontuario/depara (não aparece no menu) |
| Tags do prontuário | Rótulos por método de atendimento; ligadas por configuração da clínica (PRONTUARIO_TAGS). | Manuais "Uso do Prontuário" e "Auditoria de Prontuário" |

> ⚠️ Resumo dos cuidados: (1) crie primeiro o tipo e as alíneas; (2) evite excluir ou reordenar alíneas de um tipo já em uso, pois isso muda o formulário dos prontuários em andamento; (3) tipo com prontuários não pode ser excluído; (4) textos padrão são pessoais de cada profissional.
