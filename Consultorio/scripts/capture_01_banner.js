// Verifica a data sugerida no modal de presença. Agenda Diego em 30/12, abre Presença (sem salvar), desmarca.
const path = require('path');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('C:/Projetos/W_Clinica/Documentacao-Entrega/_scripts-comuns/cap_common.js');
const OUT = 'C:/Projetos/W_Clinica/Documentacao-Entrega/Consultorio/scripts/screenshots';
(async () => {
  const a = await loginApi(undefined, undefined, 7);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
  page.setDefaultTimeout(20000);
  await page.route('http://localhost:49020/**', (r) => r.continue({ url: r.request().url().replace('localhost:49020', 'localhost:49041') }));
  await page.goto(APP);
  await page.evaluate((x) => {
    localStorage.setItem('_clTk', x.token); localStorage.setItem('_clNm', JSON.stringify(x.nome));
    localStorage.setItem('_clId', JSON.stringify(String(x.id))); localStorage.setItem('_clType', JSON.stringify(x.papel));
    localStorage.setItem('_clcfAux', JSON.stringify(x.clinicaConfig)); localStorage.setItem('_clk', JSON.stringify(x.permissoes || []));
  }, a);
  page.on('console', m => { if (m.type()=='error') console.log('CONSOLE', m.text().slice(0,300)) }); page.on('response', r => { if (/agenda/i.test(r.url()) && r.request().method()!='OPTIONS') console.log(r.status(), r.request().method(), r.url().replace(/.*49041/,'').slice(0,80)) });
  const pausa = (ms = 600) => page.waitForTimeout(ms);
  const fechar = async () => { for (let k = 0; k < 4; k++) { const b = page.getByRole('button', { name: /^(Pular|Entendi|Obrigado.*)$/ }); if (!(await b.count())) break; await b.first().click().catch(() => {}); await pausa(400); } };
  try {
    await page.goto(`${APP}/agenda`); await page.waitForLoadState('networkidle'); await pausa(2500); await fechar();
    await page.screenshot({ path: path.join(OUT, '01-lista-agendas.png') });
    console.log('banner:', await page.locator('.alert-info').allInnerTexts());
  } catch (e) { console.log('FALHA', e.message.split('\n')[0]); await page.screenshot({ path: path.join(OUT, 'ZZ-erro-mes.png') }); }
  await browser.close();
})();
