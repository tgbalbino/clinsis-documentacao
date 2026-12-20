// Capturas do manual de retorno. Ordem: setup_dados.js preparar; capture.js <IdAgenda>; setup_dados.js presenca;
// dash.js; python doc.py; setup_dados.js limpar
const { abrir } = require('./abrir');
(async () => {
  const { browser, page, ir, shot } = await abrir();
  const erros = []; page.on('pageerror', e => erros.push(e.message));
  const espera = ms => page.waitForTimeout(ms);

  // 1. prazo: padrao 30 dias e 15 dias para a Dra. Ana
  await ir('/config/retorno-prazo');
  await page.locator('#retorno-padrao').fill('30');
  await page.getByRole('button', { name: /Salvar/ }).click();
  await espera(1200);
  await page.locator('#retorno-prof').selectOption({ label: 'Dra. Ana Modelo' });
  await page.locator('#retorno-prazo').fill('15');
  await page.getByRole('button', { name: /Incluir/ }).click();
  await espera(2500);
  await shot('01-prazo', true);

  const buscar = async () => {
    await page.getByText('Pular', { exact: true }).click({ timeout: 4000 }).catch(() => {});
    await espera(500);
    const b = page.getByRole('button', { name: /Buscar/ }).last();
    if (await b.isVisible()) await b.click();
    await espera(2500);
  };
  const abrirMenu = async nome => {
    await page.locator('tr', { hasText: nome }).filter({ hasText: '04/01' }).locator('button:has(i.fa-ellipsis-v)').click();
    await espera(900);
  };
  const escolherHorario = async dia => {
    await page.locator('tr', { hasText: dia }).first().locator('i.fa-plus-circle').first().click();
    await espera(3000);
  };
  const salvar = () => page.locator('.modal.show button:has-text("Salvar")').last().click();

  // o sistema avisa que o paciente ja tem agendamento (a propria consulta de origem)
  const incluirMesmoAssim = async nome => {
    const b = page.getByRole('button', { name: /Incluir mesmo assim/ });
    await b.waitFor();
    await espera(700);
    if (nome) await shot(nome);
    await b.click();
  };

  // 2. retorno dentro do prazo
  await ir('/agendamento?idAgenda=' + process.argv[2]);
  await buscar();
  await shot('02-agenda');
  await abrirMenu('Carla');
  await shot('03-menu');
  await page.getByRole('button', { name: /Agendar retorno/ }).filter({ visible: true }).first().click();
  await espera(2000);
  await shot('04-faixa');
  await escolherHorario('11/01');
  await shot('05-formulario');
  await salvar();
  await incluirMesmoAssim('06-ja-existe');
  await espera(3500);
  await shot('07-gravado');

  // 3. retorno fora do prazo
  await abrirMenu('Diego');
  await page.getByRole('button', { name: /Agendar retorno/ }).filter({ visible: true }).first().click();
  await espera(2000);
  await escolherHorario('25/01');
  await shot('08-fora-do-prazo');
  await salvar();
  await incluirMesmoAssim();
  await page.locator('#modalAgendaAvisoRetorno.show').waitFor();
  await espera(800);
  await shot('09-confirmar');
  await page.getByRole('button', { name: /Marcar mesmo assim/ }).click();
  await espera(3000);
  await shot('10-agenda-final');

  // 4. relatorio
  await ir('/relatorio/agenda/retornos');
  const datas = page.locator('input[bsdatepicker]');
  await datas.nth(0).fill('01/01/2027'); await datas.nth(0).press('Tab');
  await datas.nth(1).fill('31/01/2027'); await datas.nth(1).press('Tab');
  await page.keyboard.press('Escape');
  await page.locator('select').first().selectOption('detalhe');
  await page.getByRole('button', { name: 'Pesquisar' }).click();
  await espera(2500);
  await shot('11-relatorio', true);

  console.log('erros de tela:', erros.slice(0, 3));
  await browser.close();
})().catch(async e => { console.error(e.message.slice(0, 700)); process.exit(1); });
