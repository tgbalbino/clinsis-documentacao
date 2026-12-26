# Cadastro de Especialidades

As especialidades definem a área de atuação de cada profissional e influenciam outras rotinas: o Tipo de Cobrança determina como o profissional é pago (por sessão ou por paciente) e o Relatório Compartilhado controla quais prontuários podem ser vistos entre profissionais. Cadastre-as antes dos profissionais, das tabelas de valores e da agenda.

## Documentação em PDF

- [📄 Manual em PDF](../assets/Cadastro-de-Especialidades/Documentacao_Especialidade_Simplificado.pdf)

## Vídeo narrado

<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;max-width:100%;"><iframe src="https://www.youtube.com/embed/mtXmqvbPCkM?rel=0" title="Vídeo narrado" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>

[Abrir no YouTube](https://youtu.be/mtXmqvbPCkM)

## Conteúdo completo do manual

---


_"Tipo de Cobrança" e "Relatório Compartilhado(Prontuários)" explicados com exemplos_

Versão 1.1 — 26/12/2026

O cadastro de Especialidade (Psicologia, Fisioterapia, Fonoaudiologia, etc.) tem duas configurações que mudam o comportamento de outras partes do sistema, mas cujo efeito nem sempre é óbvio pelo nome: Tipo de Cobrança (usada só no Pagamento de Profissionais) e Relatório Compartilhado(Prontuários) (usada só no Prontuário). Este manual explica as duas em detalhe, com exemplos.


---

## Barra de ações

A lista de Especialidades tem, no alto, o botão azul Novo (em destaque), o botão Filtros — com contador de filtros aplicados e um ✕ para limpar tudo — e o botão de Atualizar, só com o ícone. Só a lista rola; o título e a barra de ações ficam sempre visíveis. A coluna "Relatório Compartilhado" mostra o nível configurado em cada especialidade.

## Onde fica o cadastro

Acesso em Configurações → Especialidade (rota aux/especialidade). Além de Descrição, Abreviação e Ativo, cada especialidade tem os dois campos explicados abaixo — que não afetam o cadastro em si, e sim como outras telas do sistema se comportam para os atendimentos daquela especialidade.



## Tipo de Cobrança — usado só no Pagamento de Profissionais

Essa opção só é lida em um único lugar do sistema: o cálculo do relatório de Pagamento de Profissionais (analítico e resumido). Ela não afeta a cobrança do paciente/convênio nem a geração de guias — só quanto o profissional recebe pelo atendimento.

| Campo / Label na tela | O que é / de onde vem |
|---|---|
| Por Sessão | Paga uma vez para CADA sessão realizada (presença confirmada) no mês, dentro daquele agendamento. |
| Paciente | Paga só 1 vez por paciente/agendamento no mês, não importa quantas sessões ele teve — é um valor "fechado" por paciente, não por sessão. |

> ⚠️ Exemplo: a especialidade "Fonoaudiologia" está configurada como Por Sessão. Se o paciente João teve 4 sessões confirmadas no mês com a profissional Maria, o relatório de Pagamento de Profissionais calcula 4 sessões a pagar (4 × valor da sessão) para Maria. Já a especialidade "Avaliação Neuropsicológica" está configurada como Paciente: mesmo que o paciente tenha tido 3 sessões marcadas naquele mês, o sistema conta apenas 1 unidade a pagar — o "pacote" é pago uma única vez, e não por sessão.

Faz sentido usar Paciente em especialidades que cobram um valor fechado por avaliação ou processo (mesmo que ele tome várias sessões), e Por Sessão nas especialidades onde o profissional é remunerado por atendimento individual.

## Relatório Compartilhado(Prontuários) — usado só no Prontuário

Controla se um profissional consegue ver o prontuário já finalizado de OUTRO profissional, quando os dois atendem o mesmo paciente. Um prontuário em rascunho/digitação nunca é compartilhado, não importa a configuração — só depois de finalizado.

| Campo / Label na tela | O que é / de onde vem |
|---|---|
| Não | Prontuários finalizados dessa especialidade nunca ficam visíveis para outro profissional (só quem escreveu, ou um administrador). |
| Somente mesma especialidade | Outro profissional só vê o prontuário se ele também for da mesma especialidade E também atender aquele paciente. |
| Qualquer profissional do mesmo paciente | Qualquer profissional que atenda aquele paciente pode ver o prontuário finalizado, mesmo sendo de outra especialidade. |

> ⚠️ Exemplo: a especialidade "Psicologia" está configurada como Somente mesma especialidade. A psicóloga Ana atende o paciente Pedro e finaliza um prontuário. A psicóloga Beatriz, que também atende Pedro, consegue ver o prontuário finalizado de Ana. Mas o fisioterapeuta Carlos, que também atende Pedro, não consegue, pois não é da mesma especialidade. Se a especialidade fosse Qualquer profissional do mesmo paciente, Carlos também conseguiria ver.

Na tela de Prontuário (acesso do profissional), existe o campo "Emitente", que só aparece para o usuário logado como Profissional: ao escolher uma opção diferente de "Próprio", a lista passa a trazer também prontuários de outros profissionais — e é exatamente essa configuração da Especialidade que decide quais prontuários de terceiros aparecem nessa busca.
