// Prints do manual WhatsApp v2.0 (parte 2): lista de pacientes, aba WhatsApp do paciente (opt-out) e Agenda (respostas e status do WhatsApp).
// SOMENTE LEITURA. Uso: E2E_PERFIL=50 node capture_v2b.js
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

(async () => {
  const { browser, page, ir, shot: shotBase } = await abrir(__dirname);
  const valores = {};
  const passo = async (nome, fn) => {
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log('FALHA', nome, '-', e.message.split('\n')[0]); await shotBase('ZZ-erro-' + nome, false).catch(() => {}); throw e; }
  };
  const fecharAviso = async () => { const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click(); };
  const pausa = (ms = 600) => page.waitForTimeout(ms);
  const mascarar = () => page.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/\b55\d{10,11}\b/g, '55 ••••••••••').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••'); });
    document.querySelectorAll('input').forEach((i) => { if (/\(\d{2}\) \d \d{4}-\d{4}/.test(i.value)) i.value = '(••) •••••-••••'; });
  });
  const shot = async (n, full = false) => { await mascarar(); await shotBase(n, full); };

  await passo('10-lista', async () => {
    await ir('/paciente/lista'); await fecharAviso(); await pausa(2500);
    valores.listaBotoes = (await page.locator('.content-wrapper button:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 16);
    await shot('10-pacientes-lista');
  });

  await passo('11-paciente', async () => {
    const linha = page.locator('tbody tr').filter({ hasText: 'Paciente 0006' }).first();
    await linha.locator('button, a').first().click(); await pausa(3500);
    const aba = page.locator('button.nav-link:has-text("WhatsApp")');
    valores.abaWhatsApp = await aba.count();
    if (valores.abaWhatsApp) { await aba.first().click(); await pausa(1500); }
    else { await page.getByText(/Não autorizo receber lembretes/).first().scrollIntoViewIfNeeded().catch(() => {}); }
    valores.consent = (await page.getByText(/Não autorizo receber lembretes/).first().innerText().catch(() => '')).trim();
    await mascarar();
    const alvo = page.locator('.whats-consent-wrapper').first();
    await alvo.scrollIntoViewIfNeeded(); await pausa(400);
    const bx = await alvo.boundingBox();
    await shotBase('11-paciente-aba-whatsapp', false);
    if (bx) await page.screenshot({ path: path.join(__dirname, 'screenshots', '11b-paciente-consentimento.png'), clip: { x: 253, y: Math.max(0, bx.y - 100), width: 1330, height: 150 } });
  });

  await passo('12-agenda', async () => {
    await ir('/agenda'); await fecharAviso(); await pausa(1500);
    await page.getByText('Acessar').first().click(); await page.waitForLoadState('networkidle'); await pausa(4000);
    const pular = page.getByRole('button', { name: 'Pular' }); if (await pular.count()) { await pular.first().click(); await pausa(600); }
    await shot('12a-agenda-botoes');
    valores.agendaBotoes = (await page.locator('.content-wrapper button:visible, .content-wrapper a:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 30);
    const resp = page.locator('button[title^="Respostas"], a:has-text("Respostas WhatsApp"), button:has-text("Respostas WhatsApp")').first();
    if (!(await resp.count())) { await page.getByRole('button', { name: /Mais opções/ }).first().click(); await pausa(600); }
    await page.getByText('Respostas WhatsApp').first().click(); await page.waitForSelector('.modal.show'); await pausa(3000);
    valores.respostas = {};
    for (const dia of ['Ontem', 'Amanhã', 'Hoje']) {
      await page.locator('.modal.show').last().getByRole('button', { name: new RegExp('^' + dia) }).click().catch(() => {}); await pausa(2500);
      valores.respostas[dia] = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(60, 330);
      await shot('12-agenda-respostas-' + dia.toLowerCase().replace('ã', 'a'));
    }
  });

  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v2b.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
