# Cadastro de Serviços

_Para que serve e onde é utilizado (Configurações → Serviços)_

Versão 1.2 — 26/12/2026

Um Serviço é um item simples de "nome + valor" — como um item de tabela de valores — usado como base para montar os itens de um Contrato. Este manual explica o cadastro e, principalmente, onde ele entra em uso dentro do sistema.

Assista ao vídeo narrado desta rotina: [https://youtu.be/Zk-GdESYkls](https://youtu.be/Zk-GdESYkls)

---

## O que é um Serviço

Pense num Serviço como um item de catálogo: um nome ("Sessão de Fisioterapia", "Avaliação Inicial", "Pacote 10 sessões") e um valor sugerido. Ao montar um Contrato, em vez de digitar manualmente a descrição e o valor de cada item, o usuário busca um Serviço já cadastrado e usa isso como ponto de partida.

O cadastro é bem enxuto: só Descrição e Preço. Não existe ativo/inativo, categoria, nem vínculo com convênio — e não há como excluir um Serviço já cadastrado pela tela, ele permanece disponível permanentemente na lista.

![Lista de Serviços (Configurações → Serviços), com Nome e Preço de cada um.](00-lista-servicos.png)

_Lista de Serviços (Configurações → Serviços), com Nome e Preço de cada um._

![Tela de cadastro: só dois campos, Serviço (nome) e Preço, com máscara de moeda (0,00). O botão Novo fica no cabeçalho da tela, ao lado do título.](01-cadastro-servico-vazio.png)

_Tela de cadastro: só dois campos, Serviço (nome) e Preço, com máscara de moeda (0,00). O botão Novo fica no cabeçalho da tela, ao lado do título._

## Reajuste de preços em massa

Na própria lista, o quadro Manutenção rápida de preços permite reajustar o preço de todos os serviços de uma vez. Clique em Reajustar preços, informe o percentual (use valor negativo para reduzir, por exemplo -5) e clique em Calcular prévia: a tabela mostra o preço atual e o preço novo de cada serviço, e informa quantos valores serão alterados. Nada é gravado nessa etapa.

![Quadro de manutenção de preços aberto: campo de percentual e botão "Calcular prévia".](00b-reajuste-aberto.png)

_Quadro de manutenção de preços aberto: campo de percentual e botão "Calcular prévia"._

![Prévia de um reajuste de 10%: preço atual e preço novo de cada serviço.](00c-reajuste-previa.png)

_Prévia de um reajuste de 10%: preço atual e preço novo de cada serviço._

O percentual aceito vai de mais de -100% até 1000%; fora disso, o sistema avisa e não calcula. Além disso, nenhum preço novo pode passar de R$ 99.999.999,99 (o maior valor que o sistema consegue gravar): se algum serviço ultrapassar esse limite, a prévia e a confirmação são recusadas com uma mensagem informando o percentual e o serviço afetado, e nada é alterado.

![Percentual fora da faixa aceita: o sistema avisa e não calcula a prévia.](00d-reajuste-acima-do-limite.png)

_Percentual fora da faixa aceita: o sistema avisa e não calcula a prévia._

> ⚠️ A simulação não altera os preços. Os valores só são gravados quando você clica em Confirmar reajuste, depois de conferir a prévia. Contratos já criados mantêm o valor que tinham; o novo preço vale para os serviços adicionados daqui em diante.

## Onde é utilizado: exclusivamente no módulo Contrato

> ⚠️ Apesar do nome "Serviço" sugerir algo amplo (faturamento, convênio, guias), na prática ele é usado em um único lugar do sistema: a aba "Serviços" dentro do cadastro de Contrato. Guia de Faturamento, Cobrança de Paciente e Tabela de Valores de convênio usam outro conceito (Especialidade), sem nenhuma relação com este cadastro.

Dentro de um Contrato, cada linha de serviço contratado (Serviço + Quantidade de sessões + Valor da sessão) fica registrada, e o Valor Total do Contrato é a soma de todas essas linhas — calculado automaticamente pelo sistema, sem que o usuário precise somar nada manualmente.

![Aba "Serviços" dentro do cadastro de Contrato: lista os itens já adicionados (Serviço, Qtd, Valor Sessão, Valor Total) e o botão "Novo".](02-contrato-aba-servicos.png)

_Aba "Serviços" dentro do cadastro de Contrato: lista os itens já adicionados (Serviço, Qtd, Valor Sessão, Valor Total) e o botão "Novo"._

![Ao clicar em "Novo", abre a busca de Serviço: mostra nome e preço de cada um cadastrado, com um botão verde para selecionar.](04-modal-buscar-servico-resultado.png)

_Ao clicar em "Novo", abre a busca de Serviço: mostra nome e preço de cada um cadastrado, com um botão verde para selecionar._

![Depois de escolher o Serviço, o valor sugerido já vem preenchido; falta só informar a Quantidade de sessões. O Valor Total é calculado automaticamente (Quantidade × Valor).](06-contrato-servico-qtd-preenchida.png)

_Depois de escolher o Serviço, o valor sugerido já vem preenchido; falta só informar a Quantidade de sessões. O Valor Total é calculado automaticamente (Quantidade × Valor)._

![Serviço adicionado: a linha aparece na tabela do contrato, e o "Total Serviços" do contrato é atualizado.](07-contrato-servico-adicionado.png)

_Serviço adicionado: a linha aparece na tabela do contrato, e o "Total Serviços" do contrato é atualizado._

## Outros pontos onde o Serviço aparece

| Campo / Label na tela | Origem no banco de dados (fórmula) | Onde é calculado |
|---|---|---|
| Cálculo do Valor Total do Contrato | A soma de todas as linhas de serviço do contrato define o valor total dele, usado depois para comparar com os pagamentos/acertos lançados ("Falta Acertar"). | ContratoServicoRepository.cs |
| Renovação de Contrato | Ao renovar um contrato, o sistema copia automaticamente os mesmos Serviços/quantidades/valores para o contrato novo. Se o contrato antigo não tiver nenhum serviço, a renovação é bloqueada. | ContratoRenovacaoService.cs |
| Impressão do Contrato | No layout de impressão do contrato (Configurações → Layout Contrato), existe um placeholder "TabelaServicos" que renderiza a lista de serviços contratados no PDF/documento impresso. | contrato-laiout-config.component.ts |

> ⚠️ Um Serviço só pode ser adicionado, alterado ou removido de um contrato enquanto ele estiver ativo e ainda não assinado (nem com uma solicitação de assinatura eletrônica em andamento) — depois de assinado, o contrato fica travado.
