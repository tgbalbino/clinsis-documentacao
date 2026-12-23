// Captura do caminho do médico (vídeo 3): Atendimento -> Pacientes do dia -> Receber, selo Pago.
// Roda depois do capture.js. Agenda o Paciente Diego com o Dr. Bruno hoje (como administrador) e recebe como o médico.
// Banco local de teste (clínica 7); nunca produção. Login do médico: CPF e senha padrão do cadastro (Cli + 5 primeiros dígitos).
const path = require('path');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('../../_scripts-comuns/cap_common.js');

const OUT = path.join(__dirname, 'screenshots');
const PACIENTE = 'Diego';
const HOJE = new Date().toLocaleDateString('pt-BR');

async function abrir(browser, auth) {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
  page.setDefaultTimeout(20000);
  await page.route('http://localhost:49020/**', (r) => r.continue({ url: r.request().url().replace('localhost:49020', 'localhost:49041') }));
  await page.goto(APP);
  await page.evaluate((x) => {
    localStorage.setItem('_clTk', x.token); localStorage.setItem('_clNm', JSON.stringify(x.nome));
    localStorage.setItem('_clId', JSON.stringify(String(x.id))); localStorage.setItem('_clType', JSON.stringify(x.papel));
    localStorage.setItem('_clcfAux', JSON.stringify(x.clinicaConfig)); localStorage.setItem('_clk', JSON.stringify(x.permissoes || []));
  }, auth);
  return page;
}
const util = (page) => {
  const pausa = (ms = 600) => page.waitForTimeout(ms);
  const fechar = async () => { for (let k = 0; k < 4; k++) { const b = page.getByRole('button', { name: /^(Pular|Entendi|Obrigado.*)$/ }); if (!(await b.count())) break; await b.first().click().catch(() => {}); await pausa(400); } };
  const ir = async (rota) => { await page.goto(`${APP}${rota}`); await page.waitForLoadState('networkidle'); await pausa(1200); await fechar(); };
  const shot = async (nome) => { await page.addStyleTag({ content: '#li_testes { display: none !important; }' }).catch(() => {}); await page.mouse.move(1000, 990); await pausa(250); await page.screenshot({ path: path.join(OUT, `${nome}.png`) }); };
  return { pausa, fechar, ir, shot };
};

(async () => {
  const browser = await chromium.launch();

  // 1) administrador: agenda o paciente com o Dr. Bruno, hoje
  const adm = await abrir(browser, await loginApi(undefined, undefined, 7));
  const A = util(adm);
  await A.ir('/agenda'); await adm.getByRole('button', { name: /Acessar/ }).first().click(); await adm.waitForLoadState('networkidle'); await A.pausa(2000); await A.fechar();
  if (!(await adm.locator('tr', { hasText: PACIENTE }).count())) {
    await adm.locator('tr', { hasText: HOJE }).filter({ hasText: 'Dr. Bruno Modelo' }).first().locator('button:has(i.fa-plus), button:has(.fa-plus-circle)').click(); await A.pausa(1800);
    const m = adm.locator('.modal.show').first();
    const ent = m.getByRole('button', { name: /Entendi/ }); if (await ent.count()) await ent.click();
    await m.locator('input').first().fill(PACIENTE); await m.locator('button:has(.fa-search)').first().click(); await A.pausa(2000);
    await m.locator('tbody tr').first().locator('td').first().click(); await A.pausa(2000);
    const m2 = adm.locator('.modal.show').last(); const s = m2.locator('select');
    await s.nth(0).selectOption({ label: 'Sim' }); await s.nth(1).selectOption({ label: 'Presencial' });
    await s.nth(2).selectOption({ label: 'CON' }); await s.nth(3).selectOption({ label: 'Consulta/Sessão' });
    await m2.getByRole('button', { name: /Salvar/ }).click(); await A.pausa(3000);
  }
  await adm.close();
  console.log('ok   agendado com o Dr. Bruno');

  // 2) o médico recebe em Pacientes do dia
  const med = await abrir(browser, await loginApi('52998224725', 'Cli52998', 7));
  const M = util(med);
  await M.ir('/atendimento/pacientesdia');
  await M.shot('12-pacientes-do-dia');
  const linha = med.locator('tr', { hasText: PACIENTE }).first();
  await linha.locator('button:has-text("Receber")').first().click(); await M.pausa(2000);
  const mr = med.locator('.modal.show').last();
  await mr.locator('select:has(option:text-is("1.01 - Consulta Particular"))').selectOption({ label: '1.01 - Consulta Particular' });
  await mr.locator('select:has(option:text-is("Consultório 1"))').selectOption({ label: 'Consultório 1' });
  await mr.locator('select:has(option:text-is("Dinheiro"))').selectOption({ label: 'Dinheiro' }); await M.pausa(500);
  await M.shot('13-medico-receber');
  await med.locator('.modal.show button.btn-success:has-text("Receber")').last().click(); await M.pausa(3000);
  await M.shot('14-medico-recebido');
  const fechar = med.locator('.modal.show').last().getByRole('button', { name: /Fechar/ }); if (await fechar.count()) await fechar.first().click();
  await M.pausa(1500);
  await M.shot('15-medico-pago');
  console.log('ok   medico recebeu');
  await browser.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
