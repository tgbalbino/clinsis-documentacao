// Menu do consultório para trocar_menu_prints.py: administrador (só os módulos do consultório) e médico ("Pacientes do dia").
// O tipo da clínica é ligado só no componente do menu, no navegador; nada é gravado.
// Uso: node capturar_menu_consultorio.js <pasta_saida> medico   |   E2E_PERFIL=50 node capturar_menu_consultorio.js <pasta_saida> admin
const { abrir } = require('./cap_common.js');
const path = require('path');
const [, , OUT, QUEM] = process.argv;
(async () => {
  const { browser, page, ir } = await abrir(__dirname, { viewport: { width: 1600, height: 2400 } });
  await ir(QUEM === 'medico' ? '/atendimento/pacientesdia' : '/aux/especialidade');
  await page.waitForTimeout(900);
  console.log(page.url());
  await page.evaluate((quem) => {
    const el = document.querySelector('.main-sidebar').closest('app-sidebar') || document.querySelector('app-sidebar');
    const c = window.ng.getComponent(el); c.IsConsultorio = () => true; window.ng.applyChanges(c);
    const fora = ['/contrato', '/termos', '/protocolo', '/configuracoes?busca', '/paciente/lista'];
    document.querySelectorAll('.modal,.modal-backdrop,app-aviso-menu-novo,app-boas-vindas,app-aviso-dt-nascimento').forEach(e => { e.style.display = 'none'; });
    document.querySelectorAll('.main-sidebar li').forEach(li => {
      const a = li.querySelector(':scope > a'), b = li.querySelector(':scope > button');
      const h = (a && a.getAttribute('href')) || '';
      if (fora.some(f => h.startsWith(f)) || ['li_caixa_grupo', 'li_guia_grupo', 'li_testes'].includes(li.id) || (b && b.innerText.includes('O que mudou'))) li.style.display = 'none';
    });
  }, QUEM);
  await page.mouse.move(1000, 2300); await page.waitForTimeout(700);
  await page.screenshot({ path: path.join(OUT, QUEM === 'medico' ? 'pacientesdia-medico-230.png' : 'nenhum-consultorio-230.png'), clip: { x: 0, y: 0, width: 230, height: 2400 } });
  await browser.close();
})().catch(e => { console.error('FALHA', e.message); process.exit(1); });
