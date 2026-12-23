// Captura das telas do manual de agenda para consultório (CLI-000101) com Playwright.
// Pré-requisitos: node setup_dados.js; API em :49041 e front em :4222 (cap_common redireciona a API fixa do front);
// clínica 7 (CLINICA DR JAUM), usuário de documentação administrador. Banco local de teste; nunca produção.
// A captura agenda, marca presença e recebe de verdade: no início ela desmarca o agendamento da Paciente Carla, se existir.
const path = require('path');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
const { loginApi, APP } = require('../../_scripts-comuns/cap_common.js');

const OUT = path.join(__dirname, 'screenshots');
const PACIENTE = 'Elisa';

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

  const pausa = (ms = 600) => page.waitForTimeout(ms);
  const shot = async (nome) => { await page.addStyleTag({ content: '#li_testes { display: none !important; }' }).catch(() => {}); await page.mouse.move(1000, 990); await pausa(250); await page.screenshot({ path: path.join(OUT, `${nome}.png`) }); };
  const passo = async (nome, fn) => { try { await fn(); console.log('ok  ', nome); } catch (e) { console.log('FALHA', nome, '-', e.message.split('\n')[0]); await shot('ZZ-erro-' + nome).catch(() => {}); throw e; } };
  const ir = async (rota) => { await page.goto(`${APP}${rota}`); await page.waitForLoadState('networkidle'); await pausa(1200); await fecharAvisos(); };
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
  const abrirAgendaDoMes = async () => {
    await ir('/agenda');
    await page.getByRole('button', { name: /Acessar/ }).first().click(); await page.waitForLoadState('networkidle'); await pausa(2000); await fecharAvisos();
  };

  // ---------- preparação: desmarca a paciente de uma captura anterior ----------
  await passo('00-limpar', async () => {
    await abrirAgendaDoMes();
    if (await page.locator('tr', { hasText: PACIENTE }).count()) {
      await menuLinha('Desmarcar');
      await page.locator('.swal2-popup, .modal.show').last().getByRole('button', { name: /^Sim$/ }).click(); await pausa(2500);
    }
  });

  // ---------- VÍDEO 1: preparar a agenda do mês ----------
  await passo('01-lista-agendas', async () => { await ir('/agenda'); await shot('01-lista-agendas'); });
  await passo('02-horarios-profissional', async () => {
    await abrirAgendaDoMes();
    const idAgenda = new URL(page.url()).searchParams.get('idAgenda');
    await ir(`/agenda/profissional?idAgenda=${idAgenda}`);
    const sel = page.locator('select#apnProfissional');
    await page.waitForFunction(() => document.querySelector('select#apnProfissional')?.options.length > 1);
    await sel.selectOption({ label: 'Dra. Ana Modelo' }); await pausa(2500); await fecharAvisos();
    await shot('02-horarios-profissional');
  });

  // ---------- VÍDEO 2: agendar a consulta e marcar a presença ----------
  await passo('03-agenda-grade', async () => { await abrirAgendaDoMes(); await shot('03-agenda-grade'); });
  await passo('04-buscar-paciente', async () => {
    await page.locator('tr', { hasText: 'Dra. Ana Modelo' }).first().locator('button:has(i.fa-plus), button:has(.fa-plus-circle)').click(); await pausa(1800);
    const m = page.locator('.modal.show').first();
    const ent = m.getByRole('button', { name: /Entendi/ }); if (await ent.count()) await ent.click();
    await m.locator('input').first().fill(PACIENTE); await m.locator('button:has(.fa-search)').first().click(); await pausa(2000);
    await shot('04-buscar-paciente');
    await m.locator('tbody tr').first().locator('td').first().click(); await pausa(2000);
  });
  await passo('05-dados-agendamento', async () => {
    const m = page.locator('.modal.show').last(); const s = m.locator('select');
    await s.nth(0).selectOption({ label: 'Sim' }); await s.nth(1).selectOption({ label: 'Presencial' });
    await s.nth(2).selectOption({ label: 'CON' }); await s.nth(3).selectOption({ label: 'Consulta/Sessão' }); await pausa(500);
    await shot('05-dados-agendamento');
    await m.getByRole('button', { name: /Salvar/ }).click(); await pausa(3000);
    await shot('06-agendado');
  });
  await passo('07-presenca', async () => {
    await menuLinha('Presença'); await shot('07-presenca');
    const m = page.locator('.modal.show').last();
    await m.locator('select').first().selectOption({ label: 'PRESENTE' }); await pausa(400);
    await m.getByRole('button', { name: /Salvar/ }).click(); await pausa(2500);
    await shot('08-presente');
  });

  // ---------- VÍDEO 3: receber o pagamento pela agenda ----------
  await passo('09-receber', async () => {
    await page.locator('tr', { hasText: PACIENTE }).first().locator('button[title="Opções"]').click(); await pausa(500);
    await shot('09-menu-opcoes');
    await page.locator('.dropdown-menu a, .dropdown-menu button', { hasText: /^\s*Receber\s*$/ }).first().click(); await pausa(2000);
    const m = page.locator('.modal.show').last(); const s = m.locator('select');
    // selects do modal: quem paga, plano de contas, centro de custo, forma de pagamento, conta financeira
    await m.locator('select:has(option:text-is("1.01 - Consulta Particular"))').selectOption({ label: '1.01 - Consulta Particular' });
    await m.locator('select:has(option:text-is("Consultório 1"))').selectOption({ label: 'Consultório 1' });
    await m.locator('select:has(option:text-is("Dinheiro"))').selectOption({ label: 'Dinheiro' }); await pausa(500);
    await shot('10-receber-preenchido');
    await page.locator('.modal.show button.btn-success:has-text("Receber")').last().click(); await pausa(3000);
    await shot('11-recebido');
  });

  await browser.close();
  console.log('captura concluída');
})().catch((e) => { console.error(e.message); process.exit(1); });
