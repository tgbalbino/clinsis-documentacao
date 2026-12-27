// Telas do vídeo 1, "Preparar a Agenda" (CLI-000141): Novo com sugestão, ajuste, prévia e gravação.
// Uso: E2E_API_URL=http://localhost:49043/api E2E_APP_URL=http://localhost:4224 node capture_nova_agenda.js
// Pré-requisitos: node setup_dados.js; front com proxy de /api para a mesma API. Banco local de teste; nunca produção.
// Cria a agenda de janeiro/2027 da clínica 7 e apaga no fim. Durante a captura a clínica fica com cadastro de
// 01/12/2026, para a tela sair como a de cliente novo (sem o botão "Layout anterior", que acaba em 30/01/2027).
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('../../_scripts-comuns/cap_common.js');

const OUT = path.join(__dirname, 'screenshots');
const CLINICA = 7, ANO = 2027, MES = 1;
const sql = q => execFileSync('sqlcmd', ['-S', 'localhost', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-h', '-1', '-W', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();

(async () => {
  if (Number(sql(`SELECT COUNT(*) FROM Agenda WHERE IdClinica=${CLINICA} AND Ano=${ANO} AND Mes=${MES}`)))
    throw new Error('A clínica 7 já tem agenda de janeiro/2027: confira e apague antes de capturar.');
  const cadastro = sql(`SELECT CONVERT(varchar(23), DataCadastro, 126) FROM Clinica WHERE IdClinica=${CLINICA}`);
  sql(`UPDATE Clinica SET DataCadastro='20261201' WHERE IdClinica=${CLINICA}`);
  const browser = await chromium.launch();
  try {
    const a = await loginApi(undefined, undefined, CLINICA);
    const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
    page.setDefaultTimeout(8000);
    await page.goto(APP);
    await page.evaluate((x) => {
      localStorage.setItem('_clTk', x.token); localStorage.setItem('_clNm', JSON.stringify(x.nome));
      localStorage.setItem('_clId', JSON.stringify(String(x.id))); localStorage.setItem('_clType', JSON.stringify(x.papel));
      localStorage.setItem('_clcfAux', JSON.stringify(x.clinicaConfig)); localStorage.setItem('_clk', JSON.stringify(x.permissoes || []));
    }, a);
    const pausa = (ms = 600) => page.waitForTimeout(ms);
    const shot = async (nome) => {
      await page.addStyleTag({ content: '#li_testes { display: none !important; }' }).catch(() => {});
      await page.mouse.move(1450, 155); await pausa(300);
      await page.screenshot({ path: path.join(OUT, `${nome}.png`) }); console.log('ok  ', nome);
    };
    const fecharAvisos = async () => {
      for (let k = 0; k < 4; k++) {
        const b = page.getByRole('button', { name: /^(Pular|Entendi|Obrigado.*)$/ });
        if (!(await b.count())) break;
        await b.first().click().catch(() => {}); await pausa(400);
      }
    };

    await page.goto(`${APP}/agenda`); await page.waitForLoadState('networkidle'); await pausa(1200); await fecharAvisos();
    await shot('01-lista-agendas');

    await page.locator('app-estrutura button.btn-primary', { hasText: 'Novo' }).first().click(); await pausa(1000);
    const m = page.locator('#modalAgendaNova');
    await m.locator('select').nth(0).selectOption('01'); await m.locator('select').nth(1).selectOption(String(ANO)); await pausa(400);
    await shot('02-nova-agenda');
    await m.getByRole('button', { name: 'Salvar' }).click(); await pausa(900);
    const sim = page.locator('.modal.show button').filter({ hasText: /^\s*Sim/ }); if (await sim.count()) await sim.first().click();

    await page.waitForSelector('select#apnProfissional'); await pausa(2500); await fecharAvisos();
    await page.waitForSelector('.apn-slot.novo'); await pausa(1500);
    await page.evaluate(() => document.querySelectorAll('.ngx-toastr').forEach(e => e.click())); await pausa(800);
    await shot('03-sugestao');

    const linha = d => page.locator('.apn-data-linha').filter({ hasText: d });
    await linha('05/01/2027').locator('.apn-slot').first().click(); await pausa(250);
    await linha('05/01/2027').locator('.apn-slot').nth(1).click(); await pausa(250);
    await shot('04-ajustar');

    await page.getByRole('button', { name: 'Revisar antes de gravar' }).click(); await pausa(1500);
    await shot('05-previa');
    await page.getByRole('button', { name: 'Confirmar e gravar' }).click(); await pausa(3500);
    // o aviso verde cobre o botão Agendamento, que é citado neste passo
    await page.evaluate(() => { document.querySelectorAll('.ngx-toastr').forEach(e => e.click()); window.scrollTo(0, 0); }); await pausa(1000);
    await shot('06-gravado');
  } finally {
    await browser.close();
    sql(`UPDATE Clinica SET DataCadastro='${cadastro}' WHERE IdClinica=${CLINICA}`);
    sql(`DECLARE @a int=(SELECT IdAgenda FROM Agenda WHERE IdClinica=${CLINICA} AND Ano=${ANO} AND Mes=${MES});
         DELETE AgendaProfissionalDia WHERE IdClinica=${CLINICA} AND IdAgenda=@a; DELETE Agenda WHERE IdClinica=${CLINICA} AND IdAgenda=@a;`);
  }
  console.log('captura concluída');
})().catch((e) => { console.error('FALHA', e.message); process.exit(1); });
