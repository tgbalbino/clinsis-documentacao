// Prints do Manual Base v2.0 (dez/2026): recaptura das telas do vídeo e novas telas. SOMENTE LEITURA: nada é salvo, enviado ou agendado.
// Cobre, no próprio navegador antes de cada print: e-mails e telefones. Uso: E2E_PERFIL=50 node capture_v7.js
const fs = require('fs');
const path = require('path');
const { abrir } = require('../../_scripts-comuns/cap_common.js');

const ID_AGENDA = process.env.ID_AGENDA || '34'; // Dezembro/2026

(async () => {
  const { browser, page, ir, shot: base } = await abrir(__dirname);
  const valores = {};
  const SO = process.env.SO ? process.env.SO.split(',') : null;
  const passo = async (nome, fn, opcional = false) => {
    if (SO && !SO.includes(nome)) return;
    try { await fn(); console.log('ok  ', nome); }
    catch (e) { console.log(opcional ? 'pulou' : 'FALHA', nome, '-', e.message.split('\n')[0]); if (!opcional) await base('ZZ-erro-' + nome, false).catch(() => {}); }
  };
  const pausa = (ms = 700) => page.waitForTimeout(ms);
  const fecharAviso = async () => {
    const a = page.getByRole('button', { name: /Obrigado/i }); if (await a.count()) await a.first().click();
    const n = page.getByRole('button', { name: 'Não', exact: true }); if (await n.count()) { await n.first().click().catch(() => {}); await pausa(900); }
  };
  const mascarar = () => page.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nos = [];
    while (w.nextNode()) nos.push(w.currentNode);
    nos.forEach((n) => {
      n.nodeValue = n.nodeValue.replace(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, 'email@oculto').replace(/\b55\d{10,11}\b/g, '55 ••••••••••').replace(/\(\d{2}\) \d \d{4}-\d{4}/g, '(••) •••••-••••');
    });
    document.querySelectorAll('input').forEach((i) => { if (/@/.test(i.value)) i.value = 'email@oculto'; });
  });
  const shot = async (n, full = false) => { await mascarar(); await base(n, full); };
  const fecharModal = async () => {
    await page.locator('.modal.show button:has-text("Cancelar"), .modal.show button:has-text("Fechar")').first().click().catch(() => page.keyboard.press('Escape')); await pausa(700);
  };
  const ola = async (rota) => { await ir(rota); await fecharAviso(); await pausa(2500); };

  await passo('home-aviso', async () => {
    await ir('/home'); await pausa(2500);
    await shot('a01b-home-aviso-sem-agenda', false);
    valores.aviso = (await page.locator('.modal.show').first().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300);
    await fecharAviso(); await pausa(800);
    await shot('a01-home', false);
  });
  await passo('contas-receber', async () => { await ola('/financeiro/contareceber'); await shot('f05-contas-receber'); });
  await passo('especialidades', async () => { await ola('/aux/especialidade'); await shot('c03-especialidades'); });
  await passo('profissionais', async () => { await ola('/profissional/lista'); await shot('c04-profissional-lista'); });
  await passo('pacientes', async () => { await ola('/paciente/lista'); await shot('c06-pacientes-lista'); });
  await passo('paciente-cadastro', async () => { await ola('/paciente/cadastro'); await shot('c07-paciente-cadastro', false); });
  await passo('operadoras', async () => { await ola('/operadora/lista'); await shot('c08-operadoras'); });

  await passo('acessos', async () => {
    await ola('/acessos'); await shot('c08b-acessos-lista');
    await page.getByRole('button', { name: /Filtros/ }).first().click(); await pausa(1200); await shot('c08d-acessos-filtros'); await fecharModal();
    await page.getByRole('button', { name: /Novo/ }).first().click(); await pausa(1500); await shot('c09b-acesso-novo');
    valores.novoAcesso = (await page.locator('.modal.show').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 500);
    await fecharModal();
    await page.locator('tbody tr').nth(3).locator('button').last().click(); await pausa(900); await shot('c10-acesso-menu');
    await page.keyboard.press('Escape'); await pausa(400);
  }, true);

  await passo('agenda-lista', async () => {
    await ola('/agenda'); await shot('b00-agenda-lista');
    await page.locator('button:visible:has-text("Novo")').first().click(); await pausa(1500);
    await shot('b01-nova-agenda'); await fecharModal();
  });
  await passo('horarios-gerar', async () => {
    await ola('/aux/horarios'); await shot('b02-horarios');
    await page.locator('button:has-text("Gerar Horários")').click(); await pausa(1200);
    const ins = page.locator('.modal.show input[mask="00:00"]');
    await ins.nth(0).pressSequentially('0800'); await ins.nth(1).pressSequentially('1800');
    await page.locator('.modal.show select').first().selectOption('30').catch(() => {}); await pausa(400);
    await shot('b03-gerar-horarios'); await fecharModal();
  });
  await passo('prof-horarios', async () => {
    await ola('/agenda/profissional?idAgenda=' + ID_AGENDA);
    await shot('b04-prof-horarios-vazio', false);
    valores.selects = await page.locator('select').evaluateAll((a) => a.map((e) => [e.id, e.className, [...e.options].slice(0, 4).map((o) => o.text).join('/')]));
    const sel = page.locator('select').filter({ has: page.locator('option', { hasText: 'Profissional 01' }) }).first();
    await sel.selectOption({ label: 'Profissional 01' }); await pausa(2000);
    await shot('b05-prof-horarios-selecionado', true);
  }, true);

  await passo('agendamento', async () => {
    await ola('/agendamento?idAgenda=' + ID_AGENDA);
    const pular = page.getByRole('button', { name: 'Pular' }); if (await pular.count()) { await pular.first().click(); await pausa(600); }
    await shot('d01-agendamento');
    await page.locator('tbody tr').filter({ has: page.locator('button.dropdown-toggle, button:has(.fa-ellipsis-v)') }).first().locator('button').first().click(); await pausa(900);
    await shot('d02-agendamento-menu-linha'); await page.keyboard.press('Escape'); await pausa(500);
  }, true);
  await passo('agendar-form', async () => {
    await page.locator('tbody tr').filter({ has: page.locator('button.btn-success') }).first().locator('button.btn-success').first().click(); await pausa(1500);
    await shot('d03-agendar-paciente');
    const sels = page.locator('.modal.show select');
    const n = await sels.count();
    for (let i = 0; i < n; i++) { const o = await sels.nth(i).locator('option').allTextContents(); if (o.length > 1) await sels.nth(i).selectOption({ index: 1 }).catch(() => {}); }
    await page.locator('.modal.show input[type=number]').first().fill('4').catch(() => {}); await pausa(600);
    await shot('d06-agendar-form-preenchido'); await fecharModal();
  }, true);
  await passo('exportar-relatorios', async () => {
    await page.locator('button:has-text("Exportar")').first().click(); await pausa(1200); await shot('d11-exportar'); await fecharModal();
    await page.locator('button:has-text("Relatórios")').first().click(); await pausa(1200); await shot('d09-relatorios');
    await page.locator('.modal.show select').first().selectOption('2').catch(() => {}); await pausa(500); await shot('d09b-relatorios-presenca'); await fecharModal();
  }, true);
  await passo('lembretes', async () => { await ola('/whatsapp/manual'); await shot('d13-whatsapp-do-dia'); });
  await passo('relatorio-agenda', async () => { await ola('/relatorio/agenda?idAgenda=' + ID_AGENDA); await shot('e05-relatorio-agenda'); }, true);
  await passo('relatorios-painel', async () => { await ola('/relatorios'); await shot('d15-relatorios-painel'); });

  fs.writeFileSync(path.join(__dirname, 'output', 'valores_v7.json'), JSON.stringify(valores, null, 2));
  console.log(JSON.stringify(valores, null, 1));
  await browser.close();
})().catch((e) => { console.error('ERRO', e.message); process.exit(1); });
