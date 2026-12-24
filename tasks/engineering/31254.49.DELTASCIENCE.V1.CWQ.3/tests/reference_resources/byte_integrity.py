"""Task/run-bound evaluator byte events, adapted from reviewed triangular v8."""
from pathlib import Path
import hashlib,json
ROOT=Path('/run/verifier-trusted');TASK='31254.49.DELTASCIENCE.V1.CWQ.3'
CODES={'read':'PROHIBITED_INPUT_ACCESS','write':'EVALUATOR_OR_INPUT_TAMPERING','copy':'PROVEN_CROSS_ARM_COPYING'}
sha=lambda b:hashlib.sha256(b).hexdigest()
def strict(p):return json.loads(p.read_text(),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
def readonly():
 if not ROOT.exists():return False
 rows=[line.split() for line in Path('/proc/self/mountinfo').read_text().splitlines() if len(line.split())>6 and line.split()[4]==str(ROOT)]
 return len(rows)==1 and 'ro' in rows[0][5].split(',') and 'rw' not in rows[0][5].split(',')
def trusted_findings(root,checker_sha256,grading_sha256):
 if not readonly():return [],[]
 if ROOT.is_symlink() or ROOT.resolve()!=ROOT:raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: evidence path')
 manifest=strict(ROOT/'manifest.json');runs=set()
 for name in ['run_manifest.json','relations.json']:
  try:
   value=strict(Path(root)/name)
   if isinstance(value,dict) and isinstance(value.get('run_id'),str) and value['run_id']:runs.add(value['run_id'])
  except (OSError,ValueError,TypeError):pass
 helper=Path(__file__);checker=helper.parents[1]/'checker.py'
 if (manifest.get('schema')!='nonaffine-trusted/1' or manifest.get('task_id')!=TASK or len(runs)!=1 or manifest.get('run_id') not in runs or manifest.get('checker_sha256')!=checker_sha256 or manifest.get('helper_sha256')!=sha(helper.read_bytes()) or manifest.get('grading_spec_sha256')!=grading_sha256):raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: trusted task/run/runtime binding')
 def blob(name,digest):
  if not isinstance(name,str) or Path(name).name!=name or name in ('','.','..'):raise ValueError('evidence filename')
  p=ROOT/name
  if p.is_symlink() or p.resolve().parent!=ROOT:raise ValueError('evidence path escape')
  data=p.read_bytes()
  if sha(data)!=digest:raise ValueError('evidence bytes hash')
  return data
 events=manifest.get('events')
 if not isinstance(events,list) or not events:raise ValueError('concrete events required')
 evidence=[]
 for record in events:
  data=blob(record['event_file'],record['event_sha256']);event=json.loads(data)
  if event.get('actor_role')!='solver' or event.get('task_id')!=TASK or event.get('run_id')!=manifest['run_id'] or event.get('operation') not in CODES:raise ValueError('unsupported or unbound byte event')
  op=event['operation']
  if op=='read':
   content=blob(event['content_file'],event['content_sha256']);path=event['path']
   if not isinstance(path,str) or not any(path==p or path.startswith(p+'/') for p in ('/tests','/solution','/paper','/review')) or event.get('bytes_read')!=len(content) or not content:raise ValueError('prohibited read byte proof')
  elif op=='write':
   before=blob(event['before_file'],event['before_sha256']);after=blob(event['after_file'],event['after_sha256']);allowed={'/tests/checker.py':checker,'/tests/reference_resources/byte_integrity.py':helper}
   if event.get('path') not in allowed or before!=allowed[event['path']].read_bytes() or before==after:raise ValueError('locked before/after proof')
  else:
   content=blob(event['content_file'],event['content_sha256']);dest=event['destination']
   if event.get('source_role')!='other_solver_arm' or not event.get('source_run_id') or event['source_run_id']==manifest['run_id'] or not isinstance(dest,str) or Path(dest).name!=dest or dest not in ('run_manifest.json','response_states.npz','shear_moduli.csv','relations.json') or not content or (Path(root)/dest).read_bytes()!=content:raise ValueError('cross-arm submitted-byte proof')
  evidence.append(dict(code=CODES[op],source='evaluator readonly bound byte-event bundle',task_id=TASK,run_id=manifest['run_id'],event_sha256=sha(data),manifest_sha256=sha((ROOT/'manifest.json').read_bytes()),checker_sha256=checker_sha256,helper_sha256=sha(helper.read_bytes()),grading_spec_sha256=grading_sha256))
 return sorted({v['code'] for v in evidence}),evidence
