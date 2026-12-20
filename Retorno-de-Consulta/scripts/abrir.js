// Abre o front logado na clínica 7 (demonstração).
const path = require('path');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('../../_scripts-comuns/cap_common.js');

module.exports.abrir = async function () {
  const auth = await loginApi(undefined, undefined, 7);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  page.setDefaultTimeout(25000);
  await page.goto(APP);
  await page.evaluate((a) => {
    localStorage.setItem('_clTk', a.token);
    localStorage.setItem('_clNm', JSON.stringify(a.nome));
    localStorage.setItem('_clId', JSON.stringify(String(a.id)));
    localStorage.setItem('_clType', JSON.stringify(a.papel));
    localStorage.setItem('_clcfAux', JSON.stringify(a.clinicaConfig));
    localStorage.setItem('_clk', JSON.stringify(a.permissoes || []));
  }, auth);
  const esconder = () => page.addStyleTag({ content: '#li_testes, #toast-container { display: none !important; }' }).catch(() => {});
  const ir = async (rota) => { await page.goto(`${APP}${rota}`); await page.waitForLoadState('networkidle'); await page.waitForTimeout(1200); };
  const shot = async (nome, fullPage = false) => {
    await esconder(); await page.mouse.move(1430, 890); await page.waitForTimeout(400);
    await page.screenshot({ path: path.join(__dirname, 'screenshots', `${nome}.png`), fullPage });
  };
  return { browser, page, auth, ir, shot, esconder };
};
