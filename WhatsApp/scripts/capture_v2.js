// Prints do manual WhatsApp v2.0 (dez/2026): painel, envio manual, WhatsApp Meta (configuração, templates, disparos, mensagens,
// marketing, ausentes), aba WhatsApp do paciente, respostas na agenda.
// SOMENTE LEITURA: não envia mensagem, não sincroniza templates, não testa conexão, não importa contatos.
// Identificadores reais (WABA, Phone Number ID, telefones) são cobertos na própria página antes do print.
// Uso: E2E_PERFIL=50 node capture_v2.js   (login 55555555555 com o perfil secundário de administrador; API :49041, front :4222)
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
    document.querySelectorAll('input').forEach((i) => {
      const bloco = i.closest('.form-group, .col-md-4, .col-md-6, div');
      const l = bloco && bloco.querySelector('label');
      if (l && /WABA ID|Phone Number ID|Número de exibição/i.test(l.textContent)) i.value = '(identificador oculto)';
    });
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/\b55\d{10,11}\b/g, '55 ••••••••••').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••').replace('SIMULAÃ§Ã£O', 'SIMULAÇÃO'); });
  });
  const shot = async (n, full = false) => { await mascarar(); await shotBase(n, full); };
  const aba = async (nome) => { await page.locator('.wm-aba', { hasText: nome }).first().click(); await pausa(2500); };

  await passo('00-painel', async () => { await ir('/aux/whatsapp'); await fecharAviso(); await pausa(1500); await shot('00-painel-whatsapp'); });

  await passo('01-manual', async () => {
    await ir('/whatsapp/manual'); await pausa(2500);
    valores.manualTexto = (await page.locator('.content-wrapper p').first().innerText().catch(() => '')).trim();
    await shot('01-manual-lembretes-do-dia');
    await ir('/whatsapp/manual/msg'); await pausa(1500); await shot('02-manual-definir-mensagem');
  });

  await passo('03-config', async () => {
    await ir('/aux/whatsapp-meta'); await fecharAviso(); await pausa(3000);
    await shot('03-meta-configuracao', true);
    await page.locator('button:has-text("Ver texto")').first().click(); await pausa(1500);
    await shot('04-meta-ver-texto');
    await page.keyboard.press('Escape'); await pausa(500);
    await page.locator('.modal.show button:has-text("Fechar")').first().click().catch(() => {}); await pausa(500);
    await page.locator('button:has-text("Simular próximos envios")').click(); await pausa(4500);
    await shot('06-meta-simulacao', true);
  });

  await passo('07-templates', async () => {
    await aba('Templates'); await shot('07-meta-templates');
    await page.getByRole('button', { name: /Novo template/ }).click(); await pausa(1500);
    await shot('07b-novo-template');
    valores.novoTemplate = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 900);
    await page.locator('.modal.show button:has-text("Fechar"), .modal.show button:has-text("Cancelar"), .modal.show .modal-fechar').first().click().catch(() => page.keyboard.press('Escape')); await pausa(800);
    await page.locator('tr', { hasText: 'teste2' }).count();
    await page.locator('tr', { hasText: 'mensagem_marketing' }).getByRole('button', { name: /Excluir/ }).click(); await pausa(1500);
    await shot('07c-excluir-template');
    valores.excluirTemplate = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 900);
    await page.locator('.modal.show button:has-text("Cancelar"), .modal.show button:has-text("Fechar"), .modal.show button:has-text("Não")').first().click().catch(() => page.keyboard.press('Escape')); await pausa(800);
  });

  await passo('08-disparos', async () => { await aba('Disparos'); await shot('08-meta-disparos'); });
  await passo('09-mensagens', async () => { await aba('Mensagens'); await shot('09-meta-mensagens'); });

  await passo('13-marketing', async () => {
    await aba('Marketing'); await shot('13-marketing-publico');
    await page.getByText('2. Template e horário').first().click().catch(() => {}); await pausa(1200);
    await shot('13b-marketing-template');
    valores.marketing2 = (await page.locator('.content-wrapper').innerText()).replace(/\s+/g, ' ').slice(0, 700);
  });

  await passo('14-ausentes', async () => {
    await aba('Ausentes'); await pausa(500);
    await page.locator('#ausenciaData').fill('2026-10-27'); await pausa(300);
    await page.getByRole('button', { name: /Buscar ausentes/ }).click(); await pausa(3000);
    valores.ausentesDia = '2026-10-27';
    valores.ausentesTotal = await page.locator('.wm-resumo').innerText().catch(() => '');
    await shot('14-ausentes-manual', true);
    await page.getByRole('button', { name: 'Envio automático' }).click(); await pausa(1500);
    await shot('14b-ausentes-automatico', true);
    valores.ausentesAuto = (await page.locator('.wm-ausencias').innerText()).replace(/\s+/g, ' ').slice(0, 900);
  });

  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v2.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
