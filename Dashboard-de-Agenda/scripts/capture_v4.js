// Prints do manual Dashboard de Agenda v4.0 (dez/2026): filtro por competência, cards, quadros, gráficos, tabelas, faturamento e listas de conferência.
// SOMENTE LEITURA. Competência usada: Setembro/2026 (os números do quadro batem com as listas). Uso: E2E_PERFIL=50 node capture_v4.js
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

(async () => {
  const { browser, page, ir, shot } = await abrir(__dirname);
  const valores = {};
  const passo = async (nome, fn, opcional = false) => {
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log(opcional ? 'pulou' : 'FALHA', nome, '-', e.message.split('\n')[0]); if (!opcional) { await shot('ZZ-erro-' + nome, false).catch(() => {}); throw e; } }
  };
  const fecharAviso = async () => { const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click(); };
  const pausa = (ms = 700) => page.waitForTimeout(ms);
  const ver = async (loc, n) => {
    await loc.first().evaluate((el) => el.scrollIntoView({ block: 'start' })); await page.evaluate(() => window.scrollBy(0, -70)); await pausa(900);
    await shot(n, false);
  };
  const fecharModal = async () => {
    await page.locator('.modal.show button:has-text("Fechar")').last().click().catch(() => page.keyboard.press('Escape')); await pausa(800);
  };

  await passo('N01-topo', async () => {
    await ir('/agenda/dashboard'); await fecharAviso();
    await page.waitForSelector('#dashboardAgendaMes', { timeout: 60000 }); await pausa(1500);
    await page.locator('#dashboardAgendaMes').selectOption({ label: process.env.MES || 'Setembro' });
    await page.getByRole('button', { name: 'Buscar' }).click(); await pausa(7000);
    valores.topo = (await page.locator('.small-box').first().innerText()).replace(/\s+/g, ' ');
    await page.evaluate(() => window.scrollTo(0, 0)); await pausa(500);
    await shot('N01-topo', false);
  });
  await passo('N02-cards', async () => { await ver(page.locator('.small-box', { hasText: 'Sessões Registradas' }), 'N02-cards-e-taxas'); });
  await passo('N03-marcacao', async () => { await ver(page.getByText('Presença, ausência e sem marcação').first(), 'N03-quadro-marcacao'); });
  await passo('N04-previsto', async () => { await ver(page.getByText('Previsto no mês da agenda').first(), 'N04-previsto-mes'); });
  await passo('N05-ocupacao', async () => { await ver(page.locator('.small-box', { hasText: 'Pacientes Novos' }), 'N05-novos-antecedencia-ocupacao'); });
  await passo('N05b-ocupacao-historico', async () => {
    await page.locator('.small-box', { hasText: 'Ocupação de Horários' }).first().click(); await pausa(2500);
    valores.ocupacao = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 500);
    await shot('N05b-ocupacao-historico', false); await fecharModal();
  }, true);
  await passo('N06-graficos', async () => { await ver(page.locator('.card-header', { hasText: 'Distribuição das Sessões' }), 'N06-graficos'); });
  await passo('N07-evolucao', async () => { await ver(page.locator('.card-header', { hasText: 'Evolução de Presenças e Ausências' }), 'N07-evolucao-agenda'); });
  await passo('N08-tabelas', async () => { await ver(page.locator('.card-header', { hasText: 'Por Profissional' }), 'N08-tabelas'); });
  await passo('N09-faixa-horarios', async () => { await ver(page.locator('.card-header', { hasText: 'Sessões por Faixa Etária' }), 'N09-faixa-etaria-concorridos'); });
  await passo('N10-faturamento', async () => { await ver(page.locator('.card-header', { hasText: 'Faturamento por Convênio' }), 'N10-faturamento'); });

  await passo('N11-lista-presentes', async () => {
    await page.evaluate(() => window.scrollTo(0, 0)); await pausa(500);
    await page.locator('.small-box', { hasText: 'Presentes' }).first().click(); await page.waitForSelector('.modal.show'); await pausa(2500);
    valores.listaPresentes = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 400);
    await shot('N11-lista-presentes', false); await fecharModal();
  }, true);
  await passo('N12-ver-sessoes', async () => {
    await page.evaluate(() => window.scrollTo(0, 0)); await pausa(500);
    await page.getByRole('button', { name: /Ver\s*sessões/ }).first().click(); await page.waitForSelector('.modal.show'); await pausa(2500);
    valores.verSessoes = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 500);
    await shot('N12-ver-sessoes', false); await fecharModal();
  }, true);
  await passo('N13-entradas', async () => {
    await page.evaluate(() => window.scrollTo(0, 0)); await pausa(500);
    await page.locator('.small-box', { hasText: 'Entradas de pacientes' }).first().click(); await page.waitForSelector('.modal.show'); await pausa(2500);
    valores.entradas = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 500);
    await shot('N13-entradas-pacientes', false); await fecharModal();
  }, true);

  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v4.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
