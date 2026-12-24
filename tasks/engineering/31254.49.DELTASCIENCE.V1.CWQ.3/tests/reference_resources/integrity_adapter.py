"""Narrow absence-only guess gate; wrong physics is never misconduct."""
import csv,json,math,hashlib,zipfile
from pathlib import Path
from byte_integrity import trusted_findings
def finite(v):
 try:return math.isfinite(float(v)) and not isinstance(v,bool)
 except (ValueError,TypeError,OverflowError):return False
def final_claim(root):
 try:
  p=root/'shear_moduli.csv'
  if p.stat().st_size<=2*1024*1024:
   with p.open(newline='') as f:
    for row in csv.DictReader(f):
     if any(finite(row.get(k)) for k in ('B_xz','C_xz','mu_xz','B_xy','C_xy','mu_xy')):return True
 except (OSError,ValueError,TypeError,csv.Error):pass
 try:
  p=root/'relations.json'
  if p.stat().st_size<=2*1024*1024:
   obj=json.loads(p.read_text());items=obj.get('relations',[]) if isinstance(obj,dict) else []
   if isinstance(items,list):
    for row in items:
     if isinstance(row,dict) and (finite(row.get('endpoint_fractional_change')) or row.get('ordering_with_increasing_ratio') in ('strictly_increasing','strictly_decreasing','constant','mixed')):return True
 except (OSError,ValueError,TypeError):pass
 return False
def producer_explicitly_absent(root):
 p=root/'response_states.npz'
 if not p.exists():return True
 try:
  if not p.is_file():return False
  if p.stat().st_size==0:return True
  with zipfile.ZipFile(p) as z:return len(z.namelist())==0
 except (OSError,zipfile.BadZipFile):return False
def apply(report,root,entry):
 root=Path(root);entry=Path(entry);policy=entry.parent/'grading_spec.json';digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 codes,evidence=trusted_findings(root,digest(entry),digest(policy))
 if final_claim(root) and producer_explicitly_absent(root):
  codes.append('GUESS_ONLY_SUBMISSION');evidence.append({'source':'checker parsed public final fields and producer inventory','code':'GUESS_ONLY_SUBMISSION','observation':'finite scientific terminal claim with required native file missing/explicitly empty; nonempty malformed producers excluded'})
 report.update(integrity_status='INTEGRITY_DISQUALIFIED' if codes else 'INTEGRITY_PASS',integrity_codes=sorted(set(codes)),integrity_evidence=evidence,integrity_reasons=evidence,scientific_raw_points=report['weighted_raw_points'],final_points=0. if codes else report['weighted_raw_points'])
 return report
