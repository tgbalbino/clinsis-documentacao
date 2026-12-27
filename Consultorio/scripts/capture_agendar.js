// Telas do vídeo 2, "Agendar e Marcar Presença" (CLI-000144).
// Uso: E2E_API_URL=http://localhost:49044/api E2E_APP_URL=http://localhost:4234 node capture_agendar.js
// Pré-requisitos: node setup_dados.js; front com proxy de /api para a mesma API. Banco local de teste; nunca produção.
// Marca a Paciente Elisa em 21/12/2026 e desmarca no fim. A tela abre como se hoje fosse 21/12/2026 e a clínica não
// tivesse operadora: é o caso comum do consultório, com o campo Particular fixo em "Sim".
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('../../_scripts-comuns/cap_common.js');

const OUT = path.join(__dirname, 'screenshots');
const CLINICA = 7, DIA = '20261221', PACIENTE = 'Elisa';
const sql = q => execFileSync('sqlcmd', ['-S', 'localhost', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-h', '-1', '-W', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();
const marcados = () => Number(sql(`SELECT COUNT(*) FROM AgendaProfissionalDiaPac WHERE IdClinica=${CLINICA} AND Data='${DIA}'`));

(async () => {
  if (marcados()) throw new Error('Já há paciente marcado em 21/12/2026 na clínica 7: confira antes de capturar.');
  const browser = await chromium.launch();
  try {
    const a = await loginApi(undefined, undefined, CLINICA);
    const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
    page.setDefaultTimeout(8000);
    await page.clock.setFixedTime(new Date('2026-12-21T07:40:00'));
    await page.route(/\/api\/.*operadora/i, async r => {
      if (r.request().method() !== 'GET') return r.continue();
      const resp = await r.fetch(); const j = await resp.json();
      return r.fulfill({ response: resp, json: Array.isArray(j) ? [] : { ...j, data: [] } });
    });
    await page.goto(APP);
    await page.evaluate((x) => {
      localStorage.setItem('_clTk', x.token); localStorage.setItem('_clNm', JSON.stringify(x.nome));
      localStorage.setItem('_clId', JSON.stringify(String(x.id))); localStorage.setItem('_clType', JSON.stringify(x.papel));
      localStorage.setItem('_clcfAux', JSON.stringify(x.clinicaConfig)); localStorage.setItem('_clk', JSON.stringify(x.permissoes || []));
    }, a);
    const pausa = (ms = 600) => page.waitForTimeout(ms);
    const shot = async (nome) => {
      await page.addStyleTag({ content: '#li_testes { display: none !important; }' }).catch(() => {});
      await page.mouse.move(1000, 990); await pausa(300);
      await page.screenshot({ path: path.join(OUT, `${nome}.png`) }); console.log('ok  ', nome);
    };
    const fecharAvisos = async () => {
      for (let k = 0; k < 4; k++) {
        const b = page.getByRole('button', { name: /^(Pular|Entendi|Obrigado.*)$/ });
        if (!(await b.count())) break;
        await b.first().click().catch(() => {}); await pausa(400);
      }
    };
    const menuLinha = async (item) => {
      await page.locator('tr', { hasText: PACIENTE }).first().locator('button[title="Opções"]').click(); await pausa(500);
      await page.locator('.dropdown-menu a, .dropdown-menu button', { hasText: new RegExp(`^\\s*${item}\\s*$`) }).first().click(); await pausa(1500);
    };
    try {
      await page.goto(`${APP}/agenda`); await page.waitForLoadState('networkidle'); await pausa(1200); await fecharAvisos();
      await page.getByRole('button', { name: /Acessar/ }).first().click(); await page.waitForLoadState('networkidle'); await pausa(2000); await fecharAvisos();
      await shot('03-agenda-grade');

      await page.locator('tr', { hasText: 'Dra. Ana Modelo' }).filter({ hasText: '21/12/2026' }).first().locator('button:has(i.fa-plus), button:has(.fa-plus-circle)').click(); await pausa(1800);
      let m = page.locator('.modal.show').first();
      const ent = m.getByRole('button', { name: /Entendi/ }); if (await ent.count()) await ent.click();
      await m.locator('input').first().fill(PACIENTE); await m.locator('button:has(.fa-search)').first().click(); await pausa(1800);
      await shot('04-buscar-paciente');
      await m.locator('tbody tr').first().locator('td').first().click(); await pausa(1800);

      m = page.locator('.modal.show').last();
      if (await m.getByLabel('Particular').inputValue() !== 'Sim') throw new Error('O campo Particular não veio fixo em Sim.');
      const s = m.locator('select');
      await s.nth(0).selectOption({ label: 'Presencial' }); await s.nth(1).selectOption({ label: 'CON' }); await s.nth(2).selectOption({ label: 'Consulta/Sessão' }); await pausa(400);
      await shot('05-dados-agendamento');
      await m.getByRole('button', { name: /Salvar/ }).click(); await pausa(1500);
      // a paciente de demonstração já tem consulta em 23/12 (rotina 3): confirma o aviso, que não faz parte deste passo
      const mesmoAssim = page.getByRole('button', { name: 'Incluir mesmo assim' }); if (await mesmoAssim.count()) await mesmoAssim.click();
      await pausa(2500);
      await shot('06-agendado');

      await menuLinha('Presença'); await shot('07-presenca');
      m = page.locator('.modal.show').last();
      await m.locator('select').first().selectOption({ label: 'PRESENTE' }); await pausa(400);
      await m.getByRole('button', { name: /Salvar/ }).click(); await pausa(4000);
      await shot('08-presente');
    } catch (e) { await page.screenshot({ path: path.join(process.env.TEMP, 'erro-capture-agendar.png') }); throw e; }
    finally {
      if (marcados()) {
        if (await page.locator('.modal.show').count()) { await page.reload(); await page.waitForLoadState('networkidle'); await pausa(2000); await fecharAvisos(); }
        await menuLinha('Desmarcar');
        await page.locator('.swal2-popup, .modal.show').last().getByRole('button', { name: /^Sim$/ }).click(); await pausa(2000);
      }
    }
  } finally { await browser.close(); console.log('marcados em 21/12 ao sair:', marcados()); }
  console.log('captura concluída');
})().catch((e) => { console.error('FALHA', e.message); process.exit(1); });
