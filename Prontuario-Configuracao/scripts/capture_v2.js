// Prints do manual Prontuário - Configuração v2.0 (dez/2026). SOMENTE LEITURA: abre telas e janelas e cancela; não salva, não clona, não exclui.
// Uso: E2E_PERFIL=50 node capture_v2.js   (API :49041, front :4222 com proxy)
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

(async () => {
  const { browser, page, ir, shot } = await abrir(__dirname);
  const valores = {};
  const SO = process.env.SO ? process.env.SO.split(',') : null;
  const passo = async (nome, fn, opcional = false) => {
    if (SO && !SO.includes(nome)) return;
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log(opcional ? 'pulou' : 'FALHA', nome, '-', e.message.split('\n')[0]); if (!opcional) await shot('ZZ-erro-' + nome, false).catch(() => {}); }
  };
  const pausa = (ms = 800) => page.waitForTimeout(ms);
  const fecharAviso = async () => {
    const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click().catch(() => {});
    const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) { await n.first().click().catch(() => {}); await pausa(700); }
  };
  const fecharModal = async () => { await page.locator('.modal.show button:has-text("Cancelar"), .modal.show button:has-text("Fechar")').first().click().catch(() => page.keyboard.press('Escape')); await pausa(800); };
  const ola = async (rota) => { await ir(rota).catch(() => {}); await fecharAviso(); await pausa(2500); };

  await passo('tipos', async () => {
    await ola('/prontuario/tipos'); await shot('01-tipos');
    valores.tipos = (await page.locator('tbody tr').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').slice(0, 60));
    await page.locator('a.btn:has-text("Novo"), button.btn:has-text("Novo")').first().click(); await pausa(1200); await shot('02-tipo-novo'); await fecharModal();
    await page.locator('tr', { hasText: 'Anamnese' }).first().locator('button.btn-warning').click(); await pausa(1200); await shot('04-tipo-alterar'); await fecharModal();
    await page.locator('tr', { hasText: 'Anamnese' }).first().locator('button[title^="Clonar"]').click(); await pausa(1200); await shot('M02-clonar-modal'); await fecharModal();
  });
  await passo('alineas', async () => {
    await ola('/prontuario/alineas');
    await page.locator('select.form-control').first().selectOption({ label: 'Anamnese' }); await pausa(2000);
    await shot('08-alineas-do-tipo');
    valores.alineas = (await page.locator('tbody tr').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').slice(0, 80));
    await page.locator('button[title="Copiar"]').first().click(); await pausa(1500); await shot('07c-alinea-copiar');
    valores.copiar = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 400);
    await fecharModal();
    await page.locator('a.btn:has-text("Novo"), button.btn:has-text("Novo")').first().click(); await pausa(1200); await shot('07-alinea-nova'); await fecharModal();
    await page.locator('button:has-text("Pré-visualizar prontuário")').click(); await pausa(1500); await shot('M08-preview-prontuario');
  });
  await passo('textos', async () => {
    await ola('/prontuario/textopadrao'); await shot('12-texto-padrao-lista');
    await page.locator('a.btn:has-text("Novo"), button.btn:has-text("Novo")').first().click(); await pausa(1200); await shot('11-texto-padrao-novo'); await fecharModal();
  }, true);

  fs.writeFileSync(path.join(__dirname, 'output_v2.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
