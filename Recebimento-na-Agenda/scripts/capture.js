// Captura das telas de "Recebimento na Agenda" (Playwright). Banco local de teste; nunca produção.
// Pré-requisitos: node setup_dados.js preparar; API e front no ar (E2E_API_URL / E2E_APP_URL); E2E_PERFIL=50.
const { execFileSync } = require('child_process');
const { abrir } = require('../../_scripts-comuns/cap_common.js');
const sql = q => execFileSync('sqlcmd', ['-S', 'localhost', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-h', '-1', '-W', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();

(async () => {
  const { browser, page, auth, ir: irBase } = await abrir(__dirname);
  await page.addLocatorHandler(page.getByRole('button', { name: 'Pular', exact: true }), async b => { await b.click(); });
  const pausa = (ms = 700) => page.waitForTimeout(ms);
  const ir = async r => { await irBase(r); await page.addStyleTag({ content: '#li_testes, #toast-container { display: none !important; }' }); await pausa(2500); };
  const shot = async n => { await page.mouse.move(1500, 990); await pausa(400); await page.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) n.nodeValue = n.nodeValue.replace(/\(\d{2}\) \d ?\d{4}-\d{4}/g, '(00) 0 0000-0000'); }); await page.screenshot({ path: `${__dirname}/screenshots/${n}.png` }); console.log('ok', n); };
  const M = page.locator('#modalRecebimentoAgenda');
  const agenda = async () => { await ir('/agendamento?idAgenda=34'); await page.locator('tbody tr').first().waitFor(); await pausa(3000); };
  const linha = async g => {
    const i = await page.evaluate(g => window.ng.getComponent(document.querySelector('app-agendamento')).filtro_listagem.findIndex(x => String(x.guid).trim() === g), g);
    return page.locator('table:has(th:has-text("Paciente")) > tbody > tr:not(.agenda-detalhe-linha)').nth(i);
  };
  const menu = async g => { const l = await linha(g); await l.scrollIntoViewIfNeeded(); await l.locator('button[title="Opções"]').click(); await page.locator('.agenda-acoes-menu').waitFor(); };
  const janela = async g => { await menu(g); await page.locator('.agenda-acao-receber').click(); await M.locator('#receb-sessao-1').waitFor(); await pausa(2000); };
  const fechar = async () => { await M.getByRole('button', { name: 'Fechar' }).click(); await M.waitFor({ state: 'hidden' }); await pausa(); };
  const campo = (rotulo, i = 0) => M.locator(`div[class*="col-md"]:has(> label:text-is("${rotulo}"))`).nth(i).locator('input,select').first();
  const escolher = async (rotulo, texto, i = 0) => { const s = campo(rotulo, i); const o = (await s.locator('option').allInnerTexts()).find(t => t.toLowerCase().includes(texto.toLowerCase())); await s.selectOption({ label: o }); };
  const digitar = async (loc, v) => { await loc.click(); await loc.press('Control+a'); await loc.press('Delete'); await loc.pressSequentially(v); await loc.press('Tab'); };
  const receber = async () => { await M.getByRole('button', { name: /Receber$/ }).click(); await M.getByRole('button', { name: 'Recibo' }).waitFor(); await pausa(1500); };

  // parâmetros
  await ir('/aux/parametro');
  const escolhas = { 'Plano de conta que já vem': 'Particular', 'Centro de custo que já vem': '', 'Conta financeira que já vem': 'BANCO', 'Forma de pagamento que já vem': 'Dinheiro' };
  for (const [descricao, texto] of Object.entries(escolhas)) {
    await page.locator('tr', { hasText: descricao }).getByRole('button', { name: /Configurar/ }).click();
    const j = page.locator('.modal.show'); const op = j.locator('datalist option'); await op.first().waitFor({ state: 'attached' });
    const valores = await op.evaluateAll(o => o.map(x => x.value));
    await j.locator('input[list]').fill(valores.find(x => x.toLowerCase().includes(texto.toLowerCase())) || valores[0]);
    await j.getByRole('button', { name: 'Salvar' }).click(); await j.waitFor({ state: 'hidden' }); await pausa(1500);
  }
  await page.locator('tr', { hasText: 'Forma de pagamento que já vem' }).scrollIntoViewIfNeeded(); await shot('01-parametros');
  await ir('/aux/tabcobranca'); await shot('02-tab-cobranca');
  await ir(`/acessos/permissoes?IdUsuario=${auth.id}`); await page.getByText('receber atendimento particular', { exact: false }).first().scrollIntoViewIfNeeded().catch(() => console.log('AVISO permissão não apareceu')); await shot('03-permissao');

  // receber
  await agenda(); await menu('5792fd7003654fe'); await shot('04-menu-receber');
  await page.locator('.agenda-acao-receber').click(); await M.locator('#receb-sessao-1').waitFor(); await pausa(2000);
  await M.locator('#receb-sessao-1').check(); await pausa(); await shot('05-janela-preenchida');
  await receber(); await shot('06-recibo'); await fechar();
  await janela('7573A7888DA748B');
  await M.locator('#receb-sessao-1').check(); await M.locator('#receb-sessao-2').check(); await pausa();
  await digitar(campo('Valor'), '20,00');
  await M.getByRole('button', { name: /Outra forma/ }).click(); await escolher('Forma de pagamento', 'Pix', 1); await escolher('Conta financeira', 'BANCO', 1);
  await digitar(campo('Valor', 1), '30,00'); await shot('07-duas-formas-parcial'); await receber(); await fechar();
  await agenda(); await (await linha('5792fd7003654fe')).scrollIntoViewIfNeeded(); await shot('08-selos');

  // sem valor cadastrado
  sql('UPDATE ConfigCobrancaEspecPagto SET ValorCobrado=0 WHERE IdClinica=1 AND IdEspecialidade=4 AND IdAgendaTipoMarcacao=0');
  await agenda(); await janela('8504f2c52c8b434'); await M.locator('.aviso-sem-valor').waitFor(); await shot('09-sem-valor'); await fechar();
  sql('UPDATE ConfigCobrancaEspecPagto SET ValorCobrado=25 WHERE IdClinica=1 AND IdEspecialidade=4 AND IdAgendaTipoMarcacao=0');

  // conferência
  await ir('/financeiro/contareceber'); await shot('10-contas-a-receber');
  await ir('/relatorio/conta-receber/recebimentos');
  await page.locator('button:has-text("Filtros")').first().click(); await pausa();
  await page.locator('button:has-text("Filtrar")').first().click(); await pausa(2500); await shot('11-relatorio-recebimentos');

  // estorno
  await ir('/financeiro/contareceber');
  const titulo = page.locator('tbody tr', { hasText: 'Paciente 0018' }).filter({ hasText: '25,00' }).first();
  await titulo.getByRole('button', { name: 'Pagamento / Acerto' }).click();
  const j = page.locator('.modal.show').first(); await j.getByRole('button', { name: /Histórico/ }).click(); await pausa(2000); await shot('12-historico');
  await j.locator('button.btn-danger:has(.fa-trash)').first().click();
  const c = page.locator('.modal.show', { hasText: 'Cancelar baixa' }); await c.locator('select').waitFor(); await c.locator('select').selectOption({ index: 1 }); await shot('13-motivo-estorno');
  await c.getByRole('button', { name: /Confirmar cancelamento/ }).click(); await pausa(4000);
  await agenda(); await (await linha('5792fd7003654fe')).scrollIntoViewIfNeeded(); await shot('14-apos-estorno');
  await browser.close();
})().catch(e => { console.log('FALHA', e.message.split('\n').slice(0, 4).join(' ')); process.exit(1); });
