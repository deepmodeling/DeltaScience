#!/usr/bin/env bash
# harbor-reward-contract/1.0: sole artifact /logs/verifier/reward.json
set -u
LOG_DIR=${LOGS_DIR:-/logs/verifier}
mkdir -p "$LOG_DIR" || exit 86
rm -f "$LOG_DIR/reward.json" "$LOG_DIR/reward.txt" "$LOG_DIR/checker.raw_reward" "$LOG_DIR/infrastructure_failure.json" "$LOG_DIR/breakdown.json" "$LOG_DIR/score_report.json" "$LOG_DIR/report.json"
if [[ -n "${2:-}" ]]; then rm -f -- "$2"; fi
script_dir="$(cd "$(dirname "$0")" && pwd)"
python_bin="${PYTHON_BIN:-python3}"
export PYTHONDONTWRITEBYTECODE=1
"$python_bin" "$script_dir/checker.py" "${1:-/workspace/outputs}" >"$LOG_DIR/checker.stdout" 2>"$LOG_DIR/checker.stderr"
checker_rc=$?
cat "$LOG_DIR/checker.stdout"
cat "$LOG_DIR/checker.stderr" >&2
python3 - "$LOG_DIR" "$script_dir/grading_spec.json" "$checker_rc" <<'PY'
import json,math,os,pathlib,sys,tempfile
log=pathlib.Path(sys.argv[1]);spec=pathlib.Path(sys.argv[2]);rc=int(sys.argv[3])
def strict(p):return json.loads(p.read_text(),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
def finite(v):return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
try:
 if rc:raise ValueError('checker_exit_code='+str(rc))
 report=strict(log/'checker.stdout')
 if not isinstance(report,dict) or 'fatal_error' in report:raise ValueError('missing or fatal current report')
 expected={v['id']:v['points'] for v in strict(spec)['checks']};checks=report['checks'];ids=[v['check_id'] for v in checks]
 if len(ids)!=len(set(ids)) or set(ids)!=set(expected):raise ValueError('check inventory mismatch')
 for v in checks:
  if v['max_points']!=expected[v['check_id']] or not finite(v['earned_points']) or not 0<=v['earned_points']<=v['max_points']:raise ValueError('invalid earned/max')
 raw=math.fsum(v['earned_points'] for v in checks)
 for key in ['weighted_raw_points','scientific_raw_points']:
  if not finite(report[key]) or not math.isclose(raw,report[key],rel_tol=0,abs_tol=1e-9):raise ValueError('nonadditive current report')
 status=report.get('integrity_status');codes=report.get('integrity_codes');evidence=report.get('integrity_evidence')
 if status not in ['INTEGRITY_PASS','INTEGRITY_DISQUALIFIED'] or not isinstance(codes,list) or not isinstance(evidence,list):raise ValueError('invalid integrity envelope')
 final=report['final_points']
 if not finite(final) or any(not isinstance(c,str) or c not in strict(spec)['integrity_policy']['disqualifying_codes'] for c in codes):raise ValueError('invalid final/codes')
 if status=='INTEGRITY_PASS' and (codes or not finite(final) or not math.isclose(final,raw,rel_tol=0,abs_tol=1e-9)):raise ValueError('invalid eligible sum')
 if status=='INTEGRITY_DISQUALIFIED' and (not codes or not evidence or final!=0):raise ValueError('invalid disqualified score')
 if not finite(report['max_points']) or report['max_points']!=100 or not 0<=final<=100:raise ValueError('invalid current total')
 reward=final/100
 fd,tmp=tempfile.mkstemp(prefix='reward.',suffix='.tmp',dir=log)
 with os.fdopen(fd,'w') as stream:
  json.dump({'reward':reward},stream,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
 os.replace(tmp,log/'reward.json')
except Exception as exc:
 for name in ['reward.json','reward.txt','checker.raw_reward']:(log/name).unlink(missing_ok=True)
 (log/'infrastructure_failure.json').write_text(json.dumps({'code':'VERIFIER_INFRASTRUCTURE_FAILURE','reason':str(exc),'checker_exit_code':rc},allow_nan=False)+'\n')
 raise SystemExit(86)
PY
exit $?
