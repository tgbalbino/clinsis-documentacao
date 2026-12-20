// Prepara os dados de demonstração do manual de consultório (CLI-000101) na clínica 7.
// Uso: node setup_dados.js   (banco local de teste; nunca produção). Pode ser repetido: só cria o que falta.
// Requer a API no ar (E2E_API_URL).
const { execFileSync } = require('child_process');
const { loginApi, API } = require('../../_scripts-comuns/cap_common.js');

const CLINICA = 7, USUARIO_DOC = 3, ANO = 2026, MES = 12;
const sql = q => execFileSync('sqlcmd', ['-S', 'localhost', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-f', '65001', '-h', '-1', '-W', '-s', '|', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();
const num = q => Number(sql(q) || 0);

(async () => {
  // duas opções de cadastro e o acesso do usuário de documentação
  sql(`UPDATE Clinica SET SomenteUmProfissional=0 WHERE IdClinica=${CLINICA}`);
  sql(`IF NOT EXISTS (SELECT 1 FROM ClinicaUsuario WHERE IdClinica=${CLINICA} AND IdUsuario=${USUARIO_DOC})
       INSERT ClinicaUsuario (IdClinica,IdUsuario,IdPerfil,IdSetor,Ativo,DtCadastro,ControlaCaixa) VALUES (${CLINICA},${USUARIO_DOC},50,2,1,GETDATE(),0)`);
  sql(`UPDATE Especialidade SET Descricao='CONSULTA', Abreviacao='CON' WHERE IdClinica=${CLINICA} AND IdEspecialidade=15`);

  const { token } = await loginApi(undefined, undefined, CLINICA);
  const api = async (metodo, rota, corpo) => {
    const r = await fetch(`${API}/${rota}`, { method: metodo, headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` }, body: corpo === undefined ? undefined : JSON.stringify(corpo) });
    const t = await r.text();
    if (!r.ok) throw new Error(`${metodo} ${rota}: ${r.status} ${t.slice(0, 600)}`);
    return t ? JSON.parse(t) : null;
  };

  // profissionais
  sql(`UPDATE Pessoa SET Nome=N'Dra. Ana Modelo' WHERE IdClinica=${CLINICA} AND IdPessoa=1`);
  const prof2 = () => num(`SELECT IdPessoa FROM Pessoa WHERE IdClinica=${CLINICA} AND EhProfissional=1 AND Nome=N'Dr. Bruno Modelo'`);
  if (!prof2()) {
    await api('POST', 'profissional/inserir', { IdClinica: CLINICA, IdMunicipio: num(`SELECT TOP 1 IdMunicipio FROM Pessoa WHERE IdClinica=${CLINICA} AND IdMunicipio>0`) || 1,
      Nome: 'Dr. Bruno Modelo', NomeAgenda: 'Dr. Bruno', CPF: '52998224725', Ativo: true, DT_Nascimento: '1985-03-10', Email: 'bruno.modelo@example.com',
      Cep: '30000000', Logradouro: 'Rua Modelo', Bairro: 'Centro', Numero: '100', Complemento: '', Tel1: '', Tel2: '', Cel1: '', Cel2: '', Locacao: '', CP: '' });
  }
  const profissionais = [1, prof2()].map(IdPessoaProf => ({ IdPessoaProf, IdProfissional: num(`SELECT IdProfissionalOrigem FROM Pessoa WHERE IdClinica=${CLINICA} AND IdPessoa=${IdPessoaProf}`) }));
  for (const p of profissionais) {
    if (!num(`SELECT COUNT(*) FROM ProfissionalEspecialidade WHERE IdClinica=${CLINICA} AND IdPessoaProf=${p.IdPessoaProf}`))
      await api('POST', 'profissionalespecialidade/inserir', { ...p, IdClinica: CLINICA, IdEspecialidade: 15 });
  }

  // horários e agenda do mês
  for (const h of ['08:30', '09:00', '09:30']) {
    if (!num(`SELECT COUNT(*) FROM Hora WHERE IdClinica=${CLINICA} AND Hora='${h}'`)) await api('POST', 'hora/inserir', { Hora: h });
  }
  const horas = sql(`SELECT IdHora FROM Hora WHERE IdClinica=${CLINICA} AND Ativo=1 AND Hora<'12:00' ORDER BY Hora`).split(/\r?\n/).map(Number);
  const agenda = () => num(`SELECT IdAgenda FROM Agenda WHERE IdClinica=${CLINICA} AND Ano=${ANO} AND Mes=${MES}`);
  if (!agenda()) await api('POST', 'agenda/inserir', { IdClinica: CLINICA, Ano: ANO, Mes: MES, CopiarAnterior: false });
  const IdAgenda = agenda();

  const dias = [21, 22, 23, 28, 29, 30];
  for (const p of profissionais) for (const d of dias) {
    const data = `${ANO}-${MES}-${d}`;
    if (num(`SELECT COUNT(*) FROM AgendaProfissionalDia WHERE IdClinica=${CLINICA} AND IdAgenda=${IdAgenda} AND IdPessoaProf=${p.IdPessoaProf} AND Data='${data}'`)) continue;
    await api('POST', 'agendaprofissionaldia/inserir/varios', { IdClinica: CLINICA, IdAgenda, IdPessoaProf: p.IdPessoaProf, IdAgendaFormato: 2,
      IdDia: new Date(`${data}T12:00:00`).getDay(), Data: data, IdUsuario: USUARIO_DOC, IdHorarios: horas });
  }

  // valor da consulta e cadastros financeiros usados no recebimento
  await api('POST', 'configcobranca/salvar', { IdClinica: CLINICA, IdEspecialidade: 15, ValorCobrado: 200, ValorCobradoDesc: 200, IdAgendaTipoMarcacao: 0 });
  if (!num(`SELECT COUNT(*) FROM PlanoConta WHERE IdClinica=${CLINICA}`)) await api('POST', 'planoconta/importar-padrao');
  if (!num(`SELECT COUNT(*) FROM CentroCusto WHERE IdClinica=${CLINICA}`)) await api('POST', 'centrocusto/importar-padrao');
  if (!num(`SELECT COUNT(*) FROM ContaFinanceira WHERE IdClinica=${CLINICA}`)) await api('POST', 'contafinanceira', { Descricao: 'Caixa do consultório' });

  // pacientes (os agendamentos são feitos pela tela, na captura)
  for (const [Nome, CPF] of [['Paciente Carla Modelo', '11144477735'], ['Paciente Diego Modelo', '12345678909'], ['Paciente Elisa Modelo', '98765432100']]) {
    if (num(`SELECT COUNT(*) FROM Pessoa WHERE IdClinica=${CLINICA} AND Nome=N'${Nome}'`)) continue;
    await api('POST', 'paciente/inserir', { IdClinica: CLINICA, Nome, IdMunicipio: num(`SELECT TOP 1 IdMunicipio FROM Pessoa WHERE IdClinica=${CLINICA} AND IdMunicipio>0`), IdSexo: 1, IdEstadoCivil: 1, Idtitular: 1,
      Alergia: false, Doenca: false, DtNascimento: '1990-05-20', Cep: '30000000', Logradouro: 'Rua Modelo', Bairro: 'Centro', Numero: '100', Complemento: '', CPF, RG: '', RG_OEM: '', RG_UF: '',
      Email: '', Cel1: '31900000000', Cel2: '', Tel1: '', Tel2: '', Mae: 'Mãe Modelo', Pai: 'Pai Modelo', Ativo: true, MedicoSolicitante: '-', IndicacaoMedica: '-', CPS: '-', Responsaveis: [] });
  }

  // o médico agenda e recebe pelo segundo perfil (Atendente) e com a permissão de recebimento
  const medico = num("SELECT IdUsuario FROM Usuario WHERE Login='52998224725'");
  sql(`UPDATE ClinicaUsuario SET IdPerfil2=20 WHERE IdClinica=${CLINICA} AND IdUsuario=${medico}`);
  sql(`IF NOT EXISTS (SELECT 1 FROM ClinicaUsuarioPermissao WHERE IdClinica=${CLINICA} AND IdUsuario=${medico} AND IdTipoPermissao=4)
       INSERT ClinicaUsuarioPermissao (IdClinica,IdUsuario,IdTipoPermissao) VALUES (${CLINICA},${medico},4)`);

  console.log(JSON.stringify({ IdAgenda, profissionais, horas }));
})().catch(e => { console.error(e.message); process.exit(1); });
