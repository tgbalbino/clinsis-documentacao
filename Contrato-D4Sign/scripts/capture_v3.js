// Prints do manual Contrato D4Sign v2.0 (dez/2026). SOMENTE LEITURA: abre a configuração, a lista de contratos e contratos que JÁ têm assinatura
// (10 = aguardando assinaturas; 8 = finalizado). Não envia para assinatura, não sincroniza, não cancela, não fecha e não compartilha nada.
// E-mails, telefones, tokens e UUIDs são cobertos antes de cada print. Uso: E2E_PERFIL=50 node capture_v3.js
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
    const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) { await n.first().click().catch(() => {}); await pausa(700); }
  };
  const mascarar = () => page.evaluate(() => {
    const uuid = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/gi;
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, 'email@oculto').replace(uuid, '(identificador oculto)').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••'); });
    document.querySelectorAll('input, textarea').forEach((i) => { if (/@/.test(i.value) || uuid.test(i.value) || /token|secret|key/i.test(i.id + i.name + i.placeholder)) { if (i.type === 'password' || i.value) i.value = '(oculto)'; } });
  });
  const shot = async (n, full = false) => { await mascarar(); await base(n, full); };
  const ola = async (rota) => { await ir(rota).catch(() => {}); await fecharAviso(); await pausa(2500); };
  const abrirContrato = async (id) => {
    await ola('/contrato');
    await page.locator('tr').filter({ has: page.locator('td', { hasText: new RegExp('^' + id + '$') }) }).locator('button[title="Alterar contrato / serviços"]').first().click();
    await page.waitForSelector('.modal.show'); await pausa(3000);
  };

  await passo('config', async () => {
    await ola('/aux/d4sign'); await shot('00-config-d4sign');
    valores.config = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 900);
    for (const aba of ['Status', 'Auditoria']) {
      await page.locator('button, a', { hasText: new RegExp('^\\s*' + aba + '\\s*$') }).first().click().catch(() => {}); await pausa(2000);
      await shot('00-config-d4sign-' + aba.toLowerCase());
      valores['aba' + aba] = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 500);
    }
  });
  await passo('lista', async () => { await ola('/contrato'); await shot('07-lista-contratos'); valores.lista = (await page.locator('thead').first().innerText()).replace(/\s+/g, ' '); });
  await passo('aguardando', async () => {
    await abrirContrato(10);
    await shot('08-aguardando-assinaturas');
    valores.botoes10 = (await page.locator('.modal.show button:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean);
    valores.texto10 = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 700);
    await page.locator('.modal.show button:has-text("Compartilhar assinatura")').first().click(); await pausa(1500);
    await shot('09-compartilhar-assinatura');
    valores.compartilhar = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 300);
    await page.locator('.modal.show .close, .modal.show button:has-text("Fechar")').last().click().catch(() => page.keyboard.press('Escape')); await pausa(800);
  }, true);
  await passo('finalizado', async () => {
    await abrirContrato(8);
    await shot('04-contrato-fechado-automaticamente');
    valores.botoes8 = (await page.locator('.modal.show button:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean);
    await page.locator('.modal.show').getByText(/Histórico da assinatura/).first().click().catch(() => {}); await pausa(1800);
    await shot('05-historico-assinatura');
    valores.historico = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 700);
  }, true);

  fs.writeFileSync(path.join(__dirname, 'output_v3.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
