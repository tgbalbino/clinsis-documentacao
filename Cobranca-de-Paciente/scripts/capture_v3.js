// Prints do manual Cobrança de Paciente v2.0 (dez/2026). SOMENTE LEITURA: não salva configuração, não troca plano e não gera Conta a Receber
// (a janela de geração é aberta e fechada sem confirmar). Uso: E2E_PERFIL=50 node capture_v3.js
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');
const MES = '2026 - OUTUBRO';

(async () => {
  const { browser, page, ir, shot } = await abrir(__dirname);
  const valores = {};
  const pausa = (ms = 900) => page.waitForTimeout(ms);
  const fechar = async () => { const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) await n.first().click().catch(() => {}); await pausa(800); };
  const ola = async (rota) => { await ir(rota); await fechar(); await pausa(1500); };
  const texto = async (sel = 'table') => (await page.locator(sel).first().innerText()).replace(/[ \t]+/g, ' ');
  const passo = async (nome, fn) => { if (process.env.SO && !process.env.SO.split(',').includes(nome)) return; try { await fn(); console.log('ok   ', nome); } catch (e) { console.log('FALHA', nome, '-', e.message.split('\n')[0]); } };

  await passo('config', async () => {
    await ola('/aux/tabcobranca'); await shot('00-cobranca-config-especialidade', false);
    const mais = page.locator('button[title="Adicionar valor específico por tipo de marcação"]').first();
    await mais.click(); await pausa(); await shot('20-config-valor-por-tipo', false);
    await page.locator('button[title="Cancelar"]').first().click(); await pausa();
    await page.locator('[data-bs-target="#profissionais"]').click(); await pausa(1500); await shot('01-cobranca-config-profissional', false);
    await page.locator('[data-bs-target="#operadoras"]').click(); await pausa(1500); await shot('02-cobranca-config-operadora', false);
  });
  await passo('especialidades', async () => { await ola('/aux/especialidade'); await shot('21-especialidade-forma-calculo', false); });
  await passo('servicos', async () => {
    await ola('/aux/servicos'); await shot('22-servicos-lista', false);
    await page.locator('tr', { hasText: 'Jiu Semestral' }).locator('a.btn-warning').click(); await pausa(2500);
    await shot('23-servico-especialidades', false);
  });

  const filtrar = async (rota, marcados, printFiltro) => {
    await ola(rota);
    await page.click('button:has-text("Filtros")'); await page.waitForSelector('.modal.show'); await pausa();
    await page.locator('.modal.show select').first().selectOption({ label: MES });
    await page.click('.modal.show button.dropdown-toggle:has-text("Status")'); await pausa(400);
    const menu = page.locator('.modal.show .dropdown-menu.show');
    valores.menuStatus = (await menu.innerText()).split('\n').map((x) => x.trim()).filter(Boolean);
    valores.marcadosPadrao = await menu.locator('input[type=checkbox]:checked').count();
    if (marcados) {
      await menu.locator('button:has-text("Limpar")').click(); await pausa(300);
      for (const m of marcados) {
        if (!await menu.isVisible()) await page.click('.modal.show button.dropdown-toggle:has-text("Status")');
        await menu.getByText(m, { exact: true }).click(); await pausa(200);
      }
    } else await menu.locator('button:has-text("Todos")').click();
    await pausa(400);
    if (printFiltro) {
      if (!await menu.isVisible()) await page.click('.modal.show button.dropdown-toggle:has-text("Status")');
      await pausa(400); await shot(printFiltro, false);
    }
    await page.locator('.modal.show .modal-title, .modal.show h4, .modal.show h5').first().click(); await pausa(300);
    await page.click('.modal.show button:has-text("Filtrar")'); await pausa(3000);
  };
  const SINT = '/relatorio/valorreceber/agrupado';
  const linha = (nome) => page.locator('tbody tr').filter({ has: page.locator('td', { hasText: new RegExp('^\\s*' + nome + '\\s*$') }) }).first();

  await passo('sintetico', async () => {
    await ola(SINT); await shot('03-sintetico-inicial', false);
    await filtrar(SINT, null, '04-sintetico-filtro-preenchido');
    await shot('05-sintetico-resultado'); valores.todos = await texto();
    await linha('Paciente 0002').locator('button[title="Exibir dados analíticos"]').click(); await pausa(3000);
    await shot('24-detalhe-plano'); valores.detalhePlano = await texto();
    await linha('Paciente 0002').locator('button[title="Exibir dados analíticos"]').click(); await pausa(600);
    await page.locator('tbody tr input[type=checkbox]').first().check(); await pausa();
    await shot('06-sintetico-linha-selecionada', false);
    await page.click('button:has-text("Gerar Conta a Receber")'); await page.waitForSelector('.modal.show'); await pausa(2000);
    const m = page.locator('.modal.show').last();
    const d = new Date(Date.now() + 10 * 864e5).toISOString().slice(0, 10);
    const data = m.locator('input').first();
    await data.fill((await data.getAttribute('type')) === 'date' ? d : d.split('-').reverse().join('/')).catch(() => {});
    for (const sel of await m.locator('select').all()) await sel.selectOption({ index: 1 }).catch(() => {});
    for (const ng of await m.locator('ng-select').all()) { await ng.click(); await pausa(500); await page.locator('.ng-option').first().click().catch(() => {}); await pausa(300); }
    await shot('07-sintetico-modal-gerar-preenchido', false);
    valores.modal = (await page.locator('.modal.show').last().innerText()).replace(/\s+/g, ' ').slice(0, 400);
    await m.locator('button:has-text("Fechar")').click(); await pausa(800);
  });
  for (const [chave, marcados, print] of [
    ['presente', ['PRESENTE'], '16-sintetico-somente-presente'],
    ['ausentes', ['AUSENTE', 'AUSENTE - JUSTIFICATIVA'], '17-sintetico-somente-ausentes'],
    ['desmarcou', ['PAC. DESMARCOU', 'PRO. DESMARCOU'], '25-sintetico-somente-desmarcacoes'],
  ]) await passo(chave, async () => {
    await filtrar(SINT, marcados, chave === 'presente' ? '15-filtro-status-somente-presente' : null);
    await shot(print); valores[chave] = await texto();
  });
  await passo('filtroTodos', async () => { await filtrar(SINT, null, '13-filtro-status-todos'); await shot('14-sintetico-todos-status'); });
  await passo('analitico', async () => {
    await ola('/relatorio/valorreceber'); await shot('10-analitico-inicial', false);
    await filtrar('/relatorio/valorreceber', null); await shot('11-analitico-resultado'); valores.analitico = await texto();
  });

  fs.mkdirSync(path.join(__dirname, 'output'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v3.json'), JSON.stringify(valores, null, 1));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})();
