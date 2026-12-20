// Dados de demonstração do retorno de consulta: clínica 7 (nomes fictícios), agenda de janeiro/2027.
// Uso: node setup_dados.js preparar | presenca | limpar   (banco local de teste; nunca produção)
// Requer a API no ar (E2E_API_URL) e o script 245 aplicado. Não mexe na agenda de dezembro usada pelo manual de consultório.
const { execFileSync } = require('child_process');
const { loginApi, API } = require('../../_scripts-comuns/cap_common.js');

const CLINICA = 7, ANO = 2027, MES = 1, PROF = 1, ESPEC = 15, DIAS = [4, 11, 25];
const sql = q => execFileSync('sqlcmd', ['-S', 'DEV-CVE', '-d', 'a3_cli_hoje', '-E', '-C', '-I', '-b', '-f', '65001', '-h', '-1', '-W', '-s', '|', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();
const num = q => Number(sql(q) || 0);
const agenda = () => num(`SELECT IdAgenda FROM Agenda WHERE IdClinica=${CLINICA} AND Ano=${ANO} AND Mes=${MES}`);

function limpar() {
  const id = agenda();
  if (id) sql(`DELETE FROM AgendaProfissionalDiaPacObs WHERE IdClinica=${CLINICA} AND IdAgenda=${id};
    DELETE FROM AgendaProfissionalDiaPac WHERE IdClinica=${CLINICA} AND IdAgenda=${id};
    DELETE FROM AgendaProfissionalDia WHERE IdClinica=${CLINICA} AND IdAgenda=${id};
    DELETE FROM Agenda WHERE IdClinica=${CLINICA} AND IdAgenda=${id}`);
  sql(`DELETE FROM RetornoRegra WHERE IdClinica=${CLINICA};
    DELETE FROM Parametro WHERE IdClinica=${CLINICA} AND Nome='RetornoPrazoDias';
    DELETE ca FROM ConfigAuxiliar ca JOIN ConfigAuxiliarOpcoes o ON o.Id=ca.IdOpcao WHERE ca.IdClinica=${CLINICA} AND o.NOME='AG_RETORNO'`);
}

// o dashboard só conta sessão com data gravada: simula a presença antes de dash.js
function presenca() {
  const id = agenda();
  for (const [dia, n] of [[4, 1], [11, 2], [25, 4]])
    sql(`UPDATE AgendaProfissionalDiaPac SET DataS${n}=[Data], IDSTATUS_S${n}=3 WHERE IdClinica=${CLINICA} AND IdAgenda=${id} AND DAY([Data])=${dia}`);
}

async function preparar() {
  limpar();
  sql(`INSERT INTO ConfigAuxiliar (IdClinica, IdOpcao) SELECT ${CLINICA}, Id FROM ConfigAuxiliarOpcoes WHERE NOME='AG_RETORNO'`);
  const { token } = await loginApi(undefined, undefined, CLINICA);
  const api = async (metodo, rota, corpo) => {
    const r = await fetch(`${API}/${rota}`, { method: metodo, headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` }, body: corpo === undefined ? undefined : JSON.stringify(corpo) });
    const t = await r.text();
    if (!r.ok) throw new Error(`${metodo} ${rota}: ${r.status} ${t.slice(0, 600)}`);
    return t ? JSON.parse(t) : null;
  };

  const IdProfissional = num(`SELECT IdProfissionalOrigem FROM Pessoa WHERE IdClinica=${CLINICA} AND IdPessoa=${PROF}`);
  const horas = sql(`SELECT IdHora FROM Hora WHERE IdClinica=${CLINICA} AND Ativo=1 AND Hora<'11:00' ORDER BY Hora`).split(/\r?\n/).map(Number);
  await api('POST', 'agenda/inserir', { IdClinica: CLINICA, Ano: ANO, Mes: MES, CopiarAnterior: false });
  const IdAgenda = agenda();
  for (const d of DIAS) {
    const data = `${ANO}-0${MES}-${String(d).padStart(2, '0')}`;
    await api('POST', 'agendaprofissionaldia/inserir/varios', { IdClinica: CLINICA, IdAgenda, IdPessoaProf: PROF, IdAgendaFormato: 2,
      IdDia: new Date(`${data}T12:00:00`).getDay(), Data: data, IdUsuario: 3, IdHorarios: horas });
  }

  // as consultas de origem (04/01), já com presença
  for (const [i, nome] of [[0, 'Paciente Carla Modelo'], [1, 'Paciente Diego Modelo']]) {
    const IdPessoa = num(`SELECT IdPessoa FROM Pessoa WHERE IdClinica=${CLINICA} AND Nome=N'${nome}'`);
    await api('POST', 'agendaprofissionaldiapac/inserir', { IdClinica: CLINICA, IdAgenda, IdProfissional, IdPessoaProf: PROF, IdPessoa,
      IdDia: 1, IdHora: horas[i], Data: `${ANO}-0${MES}-04`, Sessoes: 1, IdEspecialidade: ESPEC, IdTipo: 1, IdOperadora: 0, IdMetodo: 1,
      IdAgendaPrograma: 1, IdAgendaTipoMarcacao: 2, Particular: 1, IDSTATUS_S1: 3, IDSTATUS_S2: -1, IDSTATUS_S3: -1, IDSTATUS_S4: -1, IDSTATUS_S5: -1 });
  }
  console.log(JSON.stringify({ IdAgenda, IdProfissional, horas, linhas: num(`SELECT COUNT(*) FROM AgendaProfissionalDiaPac WHERE IdClinica=${CLINICA} AND IdAgenda=${IdAgenda}`) }));
}

const modo = process.argv[2];
(modo === 'limpar' ? Promise.resolve(limpar()) : modo === 'presenca' ? Promise.resolve(presenca()) : preparar()).catch(e => { console.error(e.message); process.exit(1); });
