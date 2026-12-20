// Prepara (e depois desfaz) os dados de demonstração de "Recebimento na Agenda".
// Uso: node setup_dados.js preparar | limpar     (banco local de teste; nunca produção)
// "preparar" troca os nomes das linhas de hoje da agenda 34 por nomes fictícios e anota o último título existente;
// "limpar" apaga só o que foi recebido depois disso e devolve nomes, parâmetros e valor da tabela.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const SQL_SERVER = process.env.E2E_SQL_SERVER || 'localhost';
const SQL_DB = process.env.E2E_SQL_DB || 'a3_cli_hoje';
const ESTADO = path.join(__dirname, 'output', 'estado_demo.json');
const sql = q => execFileSync('sqlcmd', ['-S', SQL_SERVER, '-d', SQL_DB, '-E', '-C', '-I', '-b', '-f', '65001', '-h', '-1', '-W', '-s', '|', '-Q', `SET NOCOUNT ON; ${q}`], { encoding: 'utf8' }).trim();
const PARAMETROS = "('IdPlanoContaAgenda','IdCentroCustoAgenda','IdContaFinanceiraAgenda','IdFormaPagamentoAgenda')";

function preparar() {
  if (fs.existsSync(ESTADO)) throw new Error('já preparado: rode "limpar" antes');
  if (sql(`SELECT COUNT(*) FROM Parametro WHERE IdClinica=1 AND Nome IN ${PARAMETROS}`) !== '0') throw new Error('já há parâmetros da agenda configurados');
  const ids = sql(`SELECT IdPessoa FROM Pessoa WHERE IdClinica=1 AND (IdPessoa IN (18,35,37) OR IdPessoa IN
    (SELECT IdPessoaResponsavel FROM PessoaPacienteResponsavel WHERE IdClinica=1 AND IdPessoaPaciente IN (18,35,37)))`).split(/\r?\n/).map(Number);
  const nomes = ids.map(id => [id, sql(`SELECT Nome FROM Pessoa WHERE IdClinica=1 AND IdPessoa=${id}`)]);
  const estado = { nomes, ultimoReceber: Number(sql('SELECT ISNULL(MAX(IdReceber),0) FROM ContaReceber WHERE IdClinica=1')),
                   valorPsicologia: sql('SELECT ValorCobrado FROM ConfigCobrancaEspecPagto WHERE IdClinica=1 AND IdEspecialidade=4 AND IdAgendaTipoMarcacao=0') };
  fs.mkdirSync(path.dirname(ESTADO), { recursive: true });
  fs.writeFileSync(ESTADO, JSON.stringify(estado, null, 2));
  let resp = 0;
  for (const id of ids) {
    const novo = [18, 35, 37].includes(id) ? `Paciente ${String(id).padStart(4, '0')}` : `Responsável ${String(++resp).padStart(4, '0')}`;
    sql(`UPDATE Pessoa SET Nome=N'${novo}' WHERE IdClinica=1 AND IdPessoa=${id}`);
  }
  console.log(JSON.stringify(estado));
}

function limpar() {
  if (!fs.existsSync(ESTADO)) { console.log('nada a limpar'); return; }
  const e = JSON.parse(fs.readFileSync(ESTADO, 'utf8'));
  console.log(sql(`SET XACT_ABORT ON; BEGIN TRAN;
    DECLARE @t TABLE(id BIGINT); INSERT @t SELECT DISTINCT IdReceber FROM ContaReceberAgendaSessao WHERE IdClinica=1 AND IdReceber>${e.ultimoReceber};
    DECLARE @b TABLE(id INT); INSERT @b SELECT IdBaixa FROM ContaReceberBaixa WHERE IdClinica=1 AND IdReceber IN (SELECT id FROM @t);
    DELETE FROM MovimentoFinanceiro WHERE IdClinica=1 AND Origem=2 AND IdOrigem IN (SELECT id FROM @b) AND DataMovimento>=CAST(GETDATE() AS DATE);
    DELETE FROM ContaReceberBaixa WHERE IdClinica=1 AND IdReceber IN (SELECT id FROM @t);
    DELETE FROM ContaReceberAgendaSessao WHERE IdClinica=1 AND IdReceber IN (SELECT id FROM @t);
    DELETE FROM ContaReceber WHERE IdClinica=1 AND IdReceber IN (SELECT id FROM @t);
    DELETE FROM Parametro WHERE IdClinica=1 AND Nome IN ${PARAMETROS};
    UPDATE ConfigCobrancaEspecPagto SET ValorCobrado=${e.valorPsicologia} WHERE IdClinica=1 AND IdEspecialidade=4 AND IdAgendaTipoMarcacao=0;
    COMMIT;
    SELECT 'titulos', (SELECT COUNT(*) FROM ContaReceber), 'vinculos', (SELECT COUNT(*) FROM ContaReceberAgendaSessao), 'baixas', (SELECT COUNT(*) FROM ContaReceberBaixa), 'movimentos', (SELECT COUNT(*) FROM MovimentoFinanceiro);`));
  for (const [id, nome] of e.nomes) sql(`UPDATE Pessoa SET Nome=N'${nome.replace(/'/g, "''")}' WHERE IdClinica=1 AND IdPessoa=${id}`);
  fs.unlinkSync(ESTADO);
  console.log('nomes devolvidos:', e.nomes.length);
}

({ preparar, limpar })[process.argv[2]]();
