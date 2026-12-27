// Telas dos vídeos e manuais "Tabela de Valores" para Cobrança e para Pagamento (CLI-000146).
// Uso: E2E_API_URL=http://localhost:49043/api E2E_APP_URL=http://localhost:4224 node capture_tabelas_valores.js [cobranca|pagamento]
// Banco local de teste; nunca produção. O reajuste é confirmado de verdade na clínica 1 e os valores são devolvidos no fim.
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('C:/Projetos/W_Clinica/FrontClinica/node_modules/playwright');
process.env.E2E_PERFIL = process.env.E2E_PERFIL || '50'; // administrador
const { loginApi, APP } = require('./cap_common.js');

const RAIZ = path.join(__dirname, '..');
const CLINICA = 1;
const sql = q => execFileSync('sqlcmd', ['-S', 'localhost', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-h', '-1', '-W', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();
const COPIA = 'tempdb.dbo.cli146_';
const TABELAS = {
  ConfigCobrancaEspecPagto: { chave: ['IdEspecialidade', 'IdAgendaTipoMarcacao'], valores: ['ValorCobrado', 'ValorCobradoDesc'] },
  ConfigEspecPagto: { chave: ['IdConfigVigencia', 'IdEspecialidade', 'IdAgendaTipoMarcacao'], valores: ['Valor', 'ValorConvenio'] },
};
const diferencas = t => Number(sql(`SELECT (SELECT COUNT(*) FROM (SELECT * FROM ${t} WHERE IdClinica=${CLINICA} EXCEPT SELECT * FROM ${COPIA}${t}) a) + (SELECT COUNT(*) FROM (SELECT * FROM ${COPIA}${t} EXCEPT SELECT * FROM ${t} WHERE IdClinica=${CLINICA}) b)`));
function guardar(t) {
  if (sql(`SELECT ISNULL(OBJECT_ID('${COPIA}${t}'),0)`) !== '0') throw new Error(`Já existe cópia ${COPIA}${t} de uma captura que falhou: confira e devolva os valores antes.`);
  sql(`SELECT * INTO ${COPIA}${t} FROM ${t} WHERE IdClinica=${CLINICA}`);
}
function devolver(t) {
  const { chave, valores } = TABELAS[t];
  sql(`UPDATE a SET ${valores.map(v => `a.${v}=b.${v}`).join(', ')} FROM ${t} a JOIN ${COPIA}${t} b ON a.IdClinica=b.IdClinica AND ${chave.map(c => `a.${c}=b.${c}`).join(' AND ')}`);
  const d = diferencas(t);
  if (d) throw new Error(`${t}: ${d} linha(s) diferente(s) da cópia ${COPIA}${t}`);
  sql(`DROP TABLE ${COPIA}${t}`);
  console.log('valores devolvidos', t);
}

async function abrir(browser, auth) {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
  page.setDefaultTimeout(8000);
  // só os profissionais de demonstração na lista
  await page.route(/\/api\/.*profissional/i, async r => {
    if (r.request().method() !== 'GET') return r.continue();
    const resp = await r.fetch(); let j; try { j = await resp.json(); } catch { return r.fulfill({ response: resp }); }
    const lista = Array.isArray(j) ? j : j && j.data;
    if (!Array.isArray(lista) || !lista.length || !(lista[0].Nome || lista[0].nome)) return r.fulfill({ response: resp });
    const so = lista.filter(p => /^Profissional \d+$/i.test((p.Nome || p.nome || '').trim()));
    return r.fulfill({ response: resp, json: Array.isArray(j) ? so : { ...j, data: so } });
  });
  // a tabela de teste do banco local se chama "vigencia teste 1"; na tela sai um nome como o de uma clínica
  await page.addInitScript(() => {
    const ler = JSON.parse;
    JSON.parse = (s, f) => ler(typeof s === 'string' ? s.replace(/vigencia teste 1/g, 'Tabela 2026') : s, f);
  });
  // data sem tema comemorativo, para a tela não ficar datada
  await page.clock.setFixedTime(new Date('2026-06-02T09:00:00'));
  await page.goto(APP);
  await page.evaluate((x) => {
    localStorage.setItem('_clTk', x.token); localStorage.setItem('_clNm', JSON.stringify(x.nome));
    localStorage.setItem('_clId', JSON.stringify(String(x.id))); localStorage.setItem('_clType', JSON.stringify(x.papel));
    localStorage.setItem('_clcfAux', JSON.stringify(x.clinicaConfig)); localStorage.setItem('_clk', JSON.stringify(x.permissoes || []));
  }, auth);
  return page;
}

(async () => {
  const quais = process.argv[2] ? [process.argv[2]] : ['cobranca', 'pagamento'];
  const auth = await loginApi(undefined, undefined, CLINICA);
  const browser = await chromium.launch();
  try {
    for (const qual of quais) {
      const page = await abrir(browser, auth);
      const out = path.join(RAIZ, qual === 'cobranca' ? 'Tabela-de-Precos-Cobranca' : 'Tabela-de-Precos-Pagamento', 'scripts', 'screenshots');
      const pausa = (ms = 700) => page.waitForTimeout(ms);
      const limparAvisos = () => page.evaluate(() => document.querySelectorAll('.ngx-toastr').forEach(e => e.click()));
      const shot = async (nome, manterAviso = false) => {
        await page.addStyleTag({ content: '#li_testes { display: none !important; }' });
        if (!manterAviso) { await limparAvisos(); await pausa(800); }
        await page.mouse.move(1590, 990); await pausa(300);
        await page.screenshot({ path: path.join(out, `${nome}.png`) }); console.log('ok  ', qual, nome);
      };
      const ir = async rota => {
        await page.goto(APP + rota); await page.waitForLoadState('networkidle'); await pausa(1200);
        for (let k = 0; k < 4; k++) {
          const b = page.getByRole('button', { name: /^(Pular|Entendi.*|Obrigado.*)$/ });
          if (!(await b.count())) break;
          await b.first().click().catch(() => {}); await pausa(400);
        }
      };
      const aba = async nome => { await page.locator('#nav-tab button', { hasText: new RegExp(`^${nome}$`) }).click(); await pausa(); };
      const painel = id => page.locator(`#${id}`);
      const reajustar = async (dentro, tabela, percentual, prefixo) => {
        await dentro.getByRole('button', { name: 'Reajustar preços' }).click(); await pausa();
        await shot(prefixo[0]);
        await dentro.locator('.reajuste-card input[type="number"]').fill(percentual);
        await dentro.getByRole('button', { name: 'Calcular prévia' }).click();
        await dentro.getByRole('button', { name: 'Confirmar reajuste' }).waitFor(); await pausa();
        await shot(prefixo[1]);
        guardar(tabela);
        try {
          await dentro.getByRole('button', { name: 'Confirmar reajuste' }).click(); await pausa();
          if (prefixo[2]) await shot(prefixo[2]);
          await page.locator('button:visible', { hasText: /^\s*Sim/ }).click();
          await page.waitForSelector('.ngx-toastr'); await pausa(900);
          console.log('     aviso:', (await page.locator('.ngx-toastr').allInnerTexts()).join(' | '));
          await shot(prefixo[3], true);
        } finally { devolver(tabela); }
      };

      if (qual === 'cobranca') {
        await ir('/aux/tabcobranca'); await shot('00-aba-especialidade');
        await reajustar(painel('especialidade'), 'ConfigCobrancaEspecPagto', '8', ['01-reajuste-formulario-aberto', '02-reajuste-previa', null, '03-reajuste-confirmado']);
        await ir('/aux/tabcobranca'); await aba('Profissional');
        await painel('profissionais').locator('tr', { hasText: 'Profissional 01' }).first().locator('button:visible').first().click();
        await page.waitForSelector('.modal.show'); await pausa(1000);
        // mostra o preenchimento, sem salvar
        const jan = page.locator('.modal.show').last();
        await jan.getByRole('button', { name: 'Editar' }).first().click(); await pausa(300);
        const campos = jan.locator('tbody input[type="text"]');
        await campos.nth(0).fill('50,00'); await campos.nth(1).fill('40,00'); await campos.nth(1).blur();
        await shot('05-modal-valores-profissional');
        await ir('/aux/tabcobranca'); await aba('Operadora');
        await painel('operadoras').locator('select').first().selectOption({ index: 1 }); await pausa(1000);
        await shot('06-aba-operadora');
      } else {
        await ir('/aux/tabpagamento'); await shot('00-lista-vigencias');
        const valores = async () => {
          await page.locator('tr', { has: page.locator('.status-icone.fa-check') }).first().locator('a[title="Valores"]').click();
          await page.waitForLoadState('networkidle'); await pausa(1200);
        };
        await valores(); await aba('Especialidades'); await shot('02-aba-especialidades');
        await reajustar(painel('especialidade'), 'ConfigEspecPagto', '10', ['03-reajuste-formulario-aberto', '04-reajuste-previa', '05-reajuste-modal-confirmar', '06-reajuste-confirmado']);
        await ir('/aux/tabpagamento'); await valores(); await aba('Profissionais');
        await painel('profissionais').locator('tr', { hasText: 'Profissional 04' }).first().locator('button:visible').first().click();
        await page.waitForSelector('.modal.show'); await pausa(1000); await shot('08-modal-valores-profissional');
        await page.locator('.modal.show').last().getByRole('button', { name: 'Reajustar preços' }).click(); await pausa();
        await shot('09-reajuste-profissional-formulario');
      }
      await page.close();
    }
  } finally { await browser.close(); }
  console.log('captura concluída');
})().catch((e) => { console.error('FALHA', e.message); process.exit(1); });
