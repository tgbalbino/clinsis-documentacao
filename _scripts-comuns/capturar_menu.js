// Captura o menu lateral atual (faixa da esquerda) em cada estado, para trocar_menu_prints.py aplicar nos prints antigos.
// Só navega e lê telas. Uso: E2E_API_URL=... E2E_APP_URL=... E2E_PERFIL=50 node capturar_menu.js <pasta_saida> [estado,estado]
const { abrir } = require('./cap_common.js');
const path = require('path');
const OUT = process.argv[2];
const ESTADOS = {
  nenhum: '/aux/especialidade', agenda: '/agenda', relatorios: '/relatorios', contrato: '/contrato', inicio: '/home',
  setores: '/clinica/setores', profissionais: '/profissional/lista', operadoras: '/operadora/lista', configuracoes: '/configuracoes',
  acessos: '/acessos', clinica: '/clinica/dados', pacientes: '/paciente/lista', prontuario: '/prontuario/profissional', atendimento: '/atendimento',
  pagar: '/financeiro/contapagar', receber: '/financeiro/contareceber', movimentos: '/financeiro/movimentos',
  liquidacoes: '/financeiro/liquidacoes', cheques: '/financeiro/cheques', fluxo: '/financeiro/fluxocaixa',
  ofx: '/financeiro/conciliacao-ofx', dashfin: '/financeiro/dashboard', meucaixa: '/caixa', caixasolicitacoes: '/caixas/solicitacoes', caixas: '/caixas',
  dashagenda: '/agenda/dashboard', pessoa: '/cadastro/pessoa',
};
// Menu azul do profissional: rode sem E2E_PERFIL e com MENU=profissional. Saída: prof-<estado>-<modulos>-<largura>.png
const ESTADOS_PROF = {
  nenhum: '/prontuario/textopadrao', inicio: '/home', agenda: '/agenda', pacientes: '/paciente/lista', prontuario: '/prontuario/profissional',
  atendimento: '/atendimento', protocolo: '/protocolo', perfil: '/perfil',
};
const PROF = process.env.MENU === 'profissional';
// Clínica sem os módulos Receituário, Contrato, Termos, Caixa e Protocolo (prints do Totem, Painel, Revisão Cadastral)
const SEM_MODULOS = ['/medicamento', '/exame', '/atendimento', '/contrato', '/termos', '/caixa', '/protocolo'];
const TEMPORARIOS = ['/paciente/entrada', '/paciente/saida', '/configuracoes?busca'];
(async () => {
  const { browser, page, ir } = await abrir(__dirname, { viewport: { width: 1600, height: 2400 } });
  const so = process.argv[3];
  for (const [nome, rota] of Object.entries(PROF ? ESTADOS_PROF : ESTADOS)) {
    if (so && !so.split(',').includes(nome)) continue;
    await ir(rota);
    await page.waitForTimeout(900);
    if (!page.url().includes(rota)) { console.log('ROTA ERRADA', nome, page.url()); continue; }
    for (const modulos of ['completo', 'reduzido']) for (const larg of [230, 200]) {
      await page.evaluate(({ temp, sem, reduzido, larg }) => {
        document.querySelectorAll('.modal,.modal-backdrop,app-aviso-menu-novo,app-boas-vindas,app-aviso-dt-nascimento').forEach(e => { e.style.display = 'none'; });
        document.querySelectorAll('.main-sidebar li').forEach(li => {
          const a = li.querySelector(':scope > a'), b = li.querySelector(':scope > button');
          const h = (a && a.getAttribute('href')) || '';
          const some = temp.some(t => h.startsWith(t)) || (b && b.innerText.includes('O que mudou no menu')) || li.id === 'li_testes'
            || (reduzido && (sem.includes(h) || li.id === 'li_caixa_grupo'));
          li.style.display = some ? 'none' : '';
        });
        let st = document.getElementById('larg-doc'); if (!st) { st = document.createElement('style'); st.id = 'larg-doc'; document.head.appendChild(st); }
        st.textContent = larg === 230 ? '' : `.main-sidebar{width:${larg}px !important;} .main-sidebar .nav-link{width:calc(${larg}px - 1rem) !important;}`;
      }, { temp: TEMPORARIOS, sem: SEM_MODULOS, reduzido: modulos === 'reduzido', larg });
      await page.mouse.move(1000, 2300); await page.waitForTimeout(450);
      await page.screenshot({ path: path.join(OUT, `${PROF ? 'prof-' : ''}${nome}-${modulos}-${larg}.png`), clip: { x: 0, y: 0, width: larg, height: 2400 } });
    }
    console.log('ok', nome);
  }
  await browser.close();
})().catch(e => { console.error('FALHA', e.message); process.exit(1); });
