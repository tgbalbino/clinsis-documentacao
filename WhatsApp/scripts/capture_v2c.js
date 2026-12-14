// Prints do manual WhatsApp v2.0 (parte 3): Marketing em 3 etapas (importar CSV, template e horário, resumo).
// NÃO agenda o disparo (nunca clica em "Agendar") e não envia mensagem. A importação grava contatos de demonstração
// (números fictícios) no banco local; o final do script apaga tudo o que foi criado.
// Uso: E2E_PERFIL=50 node capture_v2c.js
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

const sql = (q) => execFileSync('sqlcmd', ['-S', 'localhost', '-d', process.env.E2E_SQL_DB || 'a3_cli_hoje', '-E', '-C', '-I', '-f', '65001', '-h', '-1', '-W', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();

(async () => {
  // CSV temporário (fora do repositório) com os números de dois pacientes de teste que já têm opt-in, lidos do banco local
  const nome = 'contatos-campanha.csv';
  const csv = path.join(require('os').tmpdir(), nome);
  const pac = sql("SELECT TOP 2 Nome + ';' + Whatsapp FROM WhatsAppMetaMarketingContato WHERE Status='ELEGIVEL' AND IdPessoa IS NOT NULL GROUP BY Nome, Whatsapp ORDER BY Nome").split(/\r?\n/).filter(Boolean);
  const rotulos = ['Contato Autorizado Um', 'Contato Autorizado Dois'];
  fs.writeFileSync(csv, ['nome;whatsapp;opt_in_marketing', ...pac.map((l, i) => rotulos[i] + ';+' + l.split(';')[1] + ';sim'), 'Contato Sem Cadastro;+5511900000001;sim', 'Contato Sem Autorização;+5511900000003;nao', 'Contato Telefone Inválido;123;sim'].join('\r\n') + '\r\n', 'utf8');
  const { browser, page, ir, shot: shotBase } = await abrir(__dirname);
  const valores = {};
  const passo = async (nome, fn) => {
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log('FALHA', nome, '-', e.message.split('\n')[0]); await shotBase('ZZ-erro-' + nome, false).catch(() => {}); throw e; }
  };
  const fecharAviso = async () => { const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click(); };
  const pausa = (ms = 600) => page.waitForTimeout(ms);
  const mascarar = () => page.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => { n.nodeValue = n.nodeValue.replace(/\+?55\d{10,11}\b/g, '+55 ••••••••••'); });
  });
  const shot = async (n, full = false) => { await mascarar(); await shotBase(n, full); };

  try {
    await passo('M1-importar', async () => {
      await ir('/aux/whatsapp-meta'); await fecharAviso(); await pausa(2500);
      await page.locator('.wm-aba', { hasText: 'Marketing' }).first().click(); await pausa(2000);
      await page.locator('#csvMarketing input[type=file], input[type=file]').first().setInputFiles(csv); await pausa(3500);
      valores.importacao = (await page.locator('.wm-resumo-cards').innerText()).replace(/\s+/g, ' ');
      await shot('13c-marketing-importado', true);
    });

    await passo('M2-template', async () => {
      await page.getByRole('button', { name: /Avançar|Continuar|Próximo|Escolher template/ }).first().click(); await pausa(2500);
      await page.locator('#campanhaMarketing').fill('Campanha de demonstração'); await pausa(300);
      const sel = page.locator('#templateMarketing');
      valores.templatesMarketing = await sel.locator('option').allInnerTexts();
      await sel.selectOption({ label: valores.templatesMarketing.find((t) => /mensagem_marketing/.test(t)) || valores.templatesMarketing[1] }); await pausa(1000);
      const amanha = new Date(Date.now() + 36 * 3600 * 1000); const p = (n) => String(n).padStart(2, '0');
      await page.locator('#dataHoraMarketing').fill(`${amanha.getFullYear()}-${p(amanha.getMonth() + 1)}-${p(amanha.getDate())}T10:00`); await pausa(500);
      await shot('13d-marketing-template', true);
    });

    // Etapa 3 (Resumo) não é capturada: o template exige imagem, e o envio dela vai para armazenamento externo.
  } finally {
    fs.writeFileSync(path.join(__dirname, 'output', 'valores_v2c.json'), JSON.stringify(valores, null, 2));
    console.log(JSON.stringify(valores, null, 1));
    await browser.close();
    sql(`DELETE FROM WhatsAppMetaMarketingContato WHERE IdImportacao IN (SELECT IdImportacao FROM WhatsAppMetaMarketingImportacao WHERE NomeArquivo='${nome}'); DELETE FROM WhatsAppMetaMarketingImportacao WHERE NomeArquivo='${nome}';`);
    try { fs.unlinkSync(csv); } catch { /* ignora */ }
    console.log('limpeza: importações restantes =', sql('SELECT COUNT(*) FROM WhatsAppMetaMarketingImportacao'));
  }
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
