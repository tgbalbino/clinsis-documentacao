// Prints da Área do Profissional v2.0 (dez/2026), com o usuário profissional de teste (55555555555, perfil Profissional). SOMENTE LEITURA:
// abre telas e prontuários existentes, não salva nada. Telefones e e-mails são cobertos antes de cada print. Uso: node capture_v14.js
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
    const x = page.locator('.modal.show button.close, .modal.show [aria-label="Fechar"], .modal.show .modal-fechar, .modal.show button:has-text("×")'); if (await x.count()) { await x.first().click().catch(() => {}); await pausa(700); }
    const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) { await n.first().click().catch(() => {}); await pausa(700); }
  };
  const mascarar = () => page.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, 'email@oculto').replace(/\b55\d{10,11}\b/g, '55 ••••••••••').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••'); });
    document.querySelectorAll('input').forEach((i) => { if (/@/.test(i.value)) i.value = 'email@oculto'; });
  });
  const shot = async (n, full = false) => { await mascarar(); await base(n, full); };
  const ola = async (rota) => { await ir(rota).catch(() => {}); await fecharAviso(); await pausa(2500); };

  await passo('home', async () => { await ola('/home'); await shot('p01-home'); valores.home = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 900); });
  await passo('audio', async () => {
    await ola('/home');
    await shot('p01b-home-evolucao-audio');
    await page.getByText('Áudios salvos').first().click(); await pausa(3000);
    valores.audios = (await page.locator('.content-wrapper, body').first().innerText()).replace(/\s+/g, ' ').slice(0, 700);
    valores.modalAudio = (await page.locator('.modal.show').last().innerText().catch(() => '')).replace(/\s+/g, ' ');
    await shot('p01c-audios-salvos');
    await page.locator('.modal.show button:has-text("Fechar")').first().click().catch(() => {}); await pausa(800);
    await page.getByText('Áudios salvos').first().click().catch(() => {}); await pausa(2500);
    valores.listaAudios = (await page.locator('.modal.show').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 600);
    await shot('p01d-audios-lista');
  }, true);
  await passo('agenda', async () => { await ola('/agenda'); await shot('p02-agenda'); });
  await passo('resumida', async () => {
    await page.locator('a:has-text("Minha agenda"), button:has-text("Minha agenda")').first().click(); await pausa(11000);
    await shot('p03-agenda-resumida'); valores.resumida = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 600);
  }, true);
  await passo('pacientes-dia', async () => {
    await ola('/agenda/pacientesdodia');
    valores.diaBotoes = (await page.locator('.content-wrapper button:visible, .content-wrapper a:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 20);
    await page.getByRole('button', { name: /Pesquisar/ }).first().click().catch(() => {}); await pausa(3500);
    await shot('p03b-pacientes-dia');
    valores.dia = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 700);
  });
  await passo('pacientes', async () => { await ola('/paciente/lista'); await shot('p04-pacientes'); });
  await passo('prontuarios', async () => {
    await ola('/prontuario/profissional');
    await shot('p05-prontuarios-filtro');
    valores.tipos = await page.locator('.modal.show select').first().locator('option').allInnerTexts().catch(() => []);
    await page.locator('.modal.show select').first().selectOption({ label: process.env.TIPO || 'Anamnese' }).catch(() => {});
    await page.locator('.modal.show button:has-text("Pesquisar")').first().click().catch(() => {}); await pausa(3500);
    await shot('p05b-prontuarios-lista');
    valores.lista = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 700);
  });
  await passo('textos-padrao', async () => { await ola('/prontuario/textopadrao'); await shot('p07-textos-padrao'); }, true);
  await passo('atendimento', async () => { await ola('/atendimento'); await shot('p08-atendimento'); }, true);
  await passo('protocolo', async () => { await ola('/protocolo'); await shot('p09-protocolo'); }, true);
  await passo('perfil', async () => { await ola('/perfil'); await shot('p10-perfil'); valores.perfil = (await page.locator('.content-wrapper').first().innerText()).replace(/\s+/g, ' ').slice(0, 600); });

  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v14.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
