import json,os,sys,traceback,secrets
from pathlib import Path
from training_evidence import inspect_checkpoints,audit,InvalidEvidence

outputs=Path(os.environ.get('OUTPUT_DIR','/app/outputs'))
log=Path(os.environ.get('VERIFIER_LOG_DIR','/logs/verifier'));log.mkdir(parents=True,exist_ok=True);log.chmod(0o700)
try:
    old=json.loads((log/'reward.json').read_text())
    bd=json.loads((log/'breakdown.json').read_text())
    if 'error' in bd:raise RuntimeError('numerical grader infrastructure error: '+str(bd['error']))
    numeric=float(old['score']);method=False;details={}
    try:
        details['checkpoints']=inspect_checkpoints(outputs,secrets.randbits(31))
        details['training_update_audits']=audit(outputs,log)
        method=True
    except InvalidEvidence as e:details['reason']=str(e)
    score=numeric+(.09 if method else 0)
    report=dict(reward=score if method else 0.0,legacy_binary_reward=float(method and score>=.89-1e-8),score=score,
                numerical_score=round(numeric,6),training_audit_score=.09 if method else 0,
                checkpoint_and_update_audit_passed=method,full_training_history_certified=False)
    (log/'method_evidence.json').write_text(json.dumps(details,indent=2,allow_nan=False)+'\n')
    (log/'reward.json').write_text(json.dumps(report,indent=2)+'\n')
    (log/'reward.txt').write_text(str(report['reward'])+'\n')
except Exception:
    for name in ['reward.txt','reward.json','legacy-reward.json']:(log/name).unlink(missing_ok=True)
    (log/'infra_error.json').write_text(json.dumps(dict(scientific_score_valid=False,error=traceback.format_exc()),indent=2))
    raise
