// Prints do manual Prontuário - Uso v2.0 (dez/2026), com o profissional de teste (55555555555). SOMENTE LEITURA: abre listas, janelas e prontuários
// existentes e não salva, não cria, não finaliza e não exclui nada. Uso: node capture_v3.js
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

(async () => {
  const { browser, page, ir, shot: base } = await abrir(__dirname);
  const valores = {};
  const SO = process.env.SO ? process.env.SO.split(',') : null;
  const passo = async (nome, fn, opcional = false) => {
    if (SO && !SO.includes(nome)) return;
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log(opcional ? 'pulou' : 'FALHA', nome, '-', e.message.split('\n')[0]); if (!opcional) await base('ZZ-erro-' + nome, false).catch(() => {}); }
  };
  const pausa = (ms = 800) => page.waitForTimeout(ms);
  const fecharAviso = async () => {
    const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click().catch(() => {});
    const x = page.locator('.modal.show button.close, .modal.show [aria-label="Fechar"]'); if (await x.count()) { await x.first().click().catch(() => {}); await pausa(600); }
    const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) { await n.first().click().catch(() => {}); await pausa(700); }
  };
  const mascarar = () => page.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, 'email@oculto').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••'); });
  });
  const shot = async (n, full = false) => { await mascarar(); await base(n, full); };
  const fecharModal = async () => { await page.locator('.modal.show button:has-text("Fechar"), .modal.show button:has-text("Cancelar")').last().click().catch(() => page.keyboard.press('Escape')); await pausa(800); };
  const ola = async (rota) => { await ir(rota).catch(() => {}); await fecharAviso(); await pausa(2500); };
  const pesquisar = async (tipo) => {
    await page.locator('.modal.show select').first().selectOption({ label: tipo });
    await page.locator('.modal.show button:has-text("Pesquisar")').first().click(); await pausa(3500);
  };

  await passo('filtro', async () => {
    await ola('/prontuario/profissional'); await shot('N01-filtro');
    valores.tipos = await page.locator('.modal.show select').first().locator('option').allInnerTexts();
    await pesquisar('Anamnese'); await shot('N02-lista');
  });
  await passo('rascunhos', async () => {
    for (const t of (valores.tipos || []).filter((t) => !/^(Selecionar|\.\.\.)/.test(t))) {
      await page.locator('.btn:visible:has-text("Pesquisa")').first().click(); await pausa(900);
      await pesquisar(t);
      const n = await page.locator('tbody tr', { hasText: 'Digita' }).count();
      valores['rascunhos_' + t] = n;
      if (n > 0) { valores.tipoRascunho = t; break; }
    }
  }, true);
  await passo('novo', async () => {
    await page.locator('.btn:visible:has-text("Novo")').first().click(); await pausa(1500); await shot('N03-novo-paciente');
    await page.getByText(/Listar Pacientes da agenda/).first().click(); await pausa(2500); await shot('N04-pacientes-agenda'); await fecharModal();
  }, true);
  await passo('visualizar', async () => {
    await page.locator('.btn:visible:has-text("Pesquisa")').first().click(); await pausa(900); await pesquisar('Anamnese');
    await page.locator('tbody tr', { hasText: 'Finalizada' }).first().locator('.btn:has(.fa-eye)').first().click(); await pausa(3500);
    await shot('N05-visualizar');
    valores.visualizar = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 500);
  });
  await passo('abrir-rascunho', async () => {
    if (!valores.tipoRascunho) throw new Error('sem rascunho');
    await ola('/prontuario/profissional');
    await pesquisar(valores.tipoRascunho);
    await page.locator('tbody tr', { hasText: 'Digita' }).first().locator('button.btn-warning, a.btn-warning, button:has(.fa-pen), button:has(.fa-edit)').first().click(); await pausa(4000);
    await shot('N06-preencher');
    valores.preencher = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 600);
  }, true);

  fs.writeFileSync(path.join(__dirname, 'output_v3.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
