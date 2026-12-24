"""Complete science comparison plus publicly specified provenance gate; unknown errors propagate."""
from pathlib import Path
import csv,gzip,hashlib,json,re,stat,sys,zlib
import numpy as np
import pandas as pd
import grader_core as core
HERE=Path(__file__).resolve().parent
TRUSTED_MANIFEST_SHA256='a02fc431a14ce2fc78eff4bbe08d6f9e49e167507ff7e4267276eb2f6ad5ed23'
V=core.ValidationError
SIGNED={'direction_C'}
AUX={'status','reason'}
def regular(root,relative):
 if not isinstance(relative,str)or not relative or Path(relative).is_absolute()or any(p in('','.','..')for p in relative.split('/')):raise V('invalid relative submission path')
 path=root
 for part in relative.split('/'):
  path=path/part
  if path.is_symlink():raise V('submission symlink path')
 try:mode=path.lstat().st_mode
 except(FileNotFoundError,NotADirectoryError)as e:raise V('missing submission file: '+relative)from e
 if not stat.S_ISREG(mode)or not path.resolve(strict=True).is_relative_to(root.resolve(strict=True)):raise V('nonregular or escaped submission file')
 return path

def submission_root(p):
 for q in[p,*p.parents]:
  if q.is_symlink():raise V('submission ancestor symlink')
 if not p.is_dir():raise V('missing submission directory')
 return p.resolve(strict=True)
def data_json(p):
 try:return core.load(p)
 except UnicodeDecodeError as e:raise V('invalid UTF8 JSON')from e

def read_table(root,name):
 if name=='relative_views.tsv':
  choices=[n for n in[name,name+'.gz']if(root/n).exists()or(root/n).is_symlink()]
  if len(choices)!=1:raise V('provide exactly one complete plain/gzip relative_views table')
  p=regular(root,choices[0]);op=gzip.open if p.suffix=='.gz'else open
 else:p=regular(root,name);op=open
 try:
  with op(p,'rt',encoding='utf-8',newline='')as f:
   rows=csv.reader(f,delimiter='\t',strict=True);head=next(rows,None)
   if head is None:raise V('empty table')
   if len(head)!=len(set(head)):raise V('duplicate table header')
   yield head
   for row in rows:
    if not row:continue
    if len(row)!=len(head):raise V('irregular table row')
    yield row
 except(csv.Error,UnicodeDecodeError,gzip.BadGzipFile,EOFError,zlib.error)as e:raise V('malformed table serialization')from e

def small_table(root,name,t):
 stream=read_table(root,name);head=next(stream);required=set(t['types'])-AUX
 if not required<=set(head):raise V('missing scientific table columns')
 positions={k:head.index(k)for k in required};rows={}
 for cells in stream:
  row={k:core.parse_cell(cells[i],t['types'][k])for k,i in positions.items()}
  for k,v in row.items():
   if v is None:
    if k not in t['nullable']:raise V('unexpected unavailable quantity')
    continue
   if t['types'][k]=='integer':
    if k in SIGNED:
     if v not in(-1,0,1):raise V('invalid signed direction')
    elif v<0:raise V('negative count/rank')
  if name=='channel_assignment.tsv':
   label=row['TMT_label'].casefold()
   try:
    from decimal import Decimal,InvalidOperation
    numeric=Decimal(label)
   except InvalidOperation:pass
   else:
    if numeric.is_finite()and numeric==numeric.to_integral_value():label=str(int(numeric))
   row['TMT_label']=label
  key=tuple(row[k]for k in t['key'])
  if key in rows:raise V('duplicate table key')
  rows[key]=row
 return rows

def big_table(root,name,t,axes,long=False):
 ids=axes['Protein.Id'];labels=axes['source_header']if long else sorted(set(axes['plex_by_source_header'].values()));idindex=pd.Index(ids);labelindex=pd.Index(labels);size=len(ids)*len(labels);seen=np.zeros(size,bool)
 keycols=['Protein.Id','source_header']if long else['Protein.Id','plex'];required=set(t['types'])-AUX;fields=[k for k in t['types']if k not in keycols and k not in AUX and k!='plex'];values={k:np.full(size,np.nan)if t['types'][k]=='number'else np.full(size,None,dtype=object)for k in fields}
 stream=read_table(root,name);head=next(stream)
 if not required<=set(head):raise V('missing scientific large-table columns')
 def consume(rows):
  d=pd.DataFrame(rows,columns=head);i=idindex.get_indexer(d[keycols[0]]);j=labelindex.get_indexer(d[keycols[1]])
  if(i<0).any()or(j<0).any():raise V('foreign source key')
  flat=i*len(labels)+j
  if len(np.unique(flat))!=len(flat)or seen[flat].any():raise V('duplicate source key')
  if long:
   expected=d['source_header'].map(axes['plex_by_source_header'])
   if not np.array_equal(expected.to_numpy(),d['plex'].to_numpy()):raise V('wrong literal source plex')
  seen[flat]=True
  for k in fields:
   typ=t['types'][k];texts=d[k].str.strip()
   if typ=='number':
    missing=texts.isin(['NA','null','']).to_numpy();z=pd.to_numeric(texts,errors='coerce').to_numpy(float)
    if((~np.isfinite(z))&(~missing)).any():raise V('invalid/nonfinite scientific number')
    if missing.any()and k not in t['nullable']:raise V('unexpected unavailable scientific number')
    z[missing]=np.nan;values[k][flat]=z
   else:
    z=[core.parse_cell(v,typ)for v in d[k]]
    for v in z:
     if v is None and k not in t['nullable']:raise V('unexpected unavailable large-table field')
     if v is not None and typ=='integer'and v<0:raise V('negative nonnegative count')
    values[k][flat]=z
 rows=[]
 for row in stream:
  rows.append(row)
  if len(rows)>=100000:consume(rows);rows=[]
 if rows:consume(rows)
 if not seen.all():raise V('missing complete source keys')
 return{'kind':'big','values':values,'size':size,'keycols':keycols,'types':t['types']}

def parse_tables(root,spec,axes):
 result={}
 for n,t in spec['tables'].items():
  if n in{'protein_plex_support.tsv','protein_plex_contrasts.tsv'}:result[n]=big_table(root,n,t,axes)
  else:result[n]={'kind':'small','rows':small_table(root,n,t)}
 t={'types':{'Protein.Id':'string','source_header':'string','plex':'string','view_R':'number','view_C':'number','diagnostic_global_centered':'number'},'nullable':['view_R','view_C','diagnostic_global_centered']};result['relative_views.tsv']=big_table(root,'relative_views.tsv',t,axes,True)
 return result

def column_equal(a,b,col,atol,rtol):
 if a['kind']=='small':
  aa=a['rows'];bb=b['rows'];same=set(aa)==set(bb)
  return same and all(core.equal(aa[k][col],bb[k][col],atol,rtol)for k in bb)
 if col in a['keycols']or col=='plex':return a['size']==b['size']
 aa=a['values'][col];bb=b['values'][col]
 if b['types'][col]=='number':
  am=np.isfinite(aa);bm=np.isfinite(bb)
  return bool(np.array_equal(am,bm)and(np.abs(aa[bm]-bb[bm])<=atol+rtol*np.abs(bb[bm])).all())
 return bool(np.equal(aa,bb).all())

def provenance(root,index):
 m=data_json(regular(root,'run_manifest.json'));core.finite_tree(m)
 if not isinstance(m,dict):raise V('manifest object required')
 for k in['schema_version','inputs','software','analysis','command','returncode']:
  if k not in m:raise V('required manifest field: '+k)
 for k,want in[('schema_version',1),('returncode',0)]:
  core.schema_check(m[k],{'type':'integer'})
  if m[k]!=want:raise V('wrong manifest '+k)
 inputs=m['inputs'];items=list(inputs.items())if isinstance(inputs,dict)else[(z.get('path'),z)for z in inputs if isinstance(z,dict)]if isinstance(inputs,list)else None
 if items is None or(isinstance(inputs,list)and len(items)!=len(inputs)):raise V('inputs mapping or record list required')
 wanted={Path(e['path']).name:e for e in index['files']if e['path'].startswith('inputs/')};normalized={}
 def name(v):
  if type(v)is not str:raise V('input logical path string required')
  for prefix in['public/inputs/','inputs/']:
   if v.startswith(prefix):v=v[len(prefix):];break
  if v not in wanted:raise V('unknown input identity')
  return v
 for raw,z in items:
  if not isinstance(z,dict)or'sha256'not in z or'bytes'not in z:raise V('input record shape')
  k=name(raw)
  if'path'in z and name(z['path'])!=k:raise V('conflicting input identity')
  if k in normalized:raise V('duplicate normalized input identity')
  core.schema_check(z['bytes'],{'type':'integer','minimum':0});h=z['sha256']
  if type(h)is not str or re.fullmatch('[0-9A-Fa-f]{64}',h)is None:raise V('invalid input SHA')
  if z['bytes']!=wanted[k]['bytes']or h.casefold()!=wanted[k]['sha256']:raise V('wrong declared scientific input bytes/SHA')
  normalized[k]=True
 if set(normalized)!=set(wanted):raise V('incomplete declared input set')
 software=m['software']
 if not isinstance(software,dict)or not software:raise V('software version mapping required')
 tools={}
 for k,v in software.items():
  if not isinstance(k,str)or not k or not isinstance(v,str)or not v:raise V('software version string required')
  key=k.casefold()
  if key in tools and tools[key]!=v:raise V('conflicting capitalization software alias')
  tools[key]=v
 analysis=m['analysis']
 if not isinstance(analysis,dict)or'path'not in analysis or'sha256'not in analysis:raise V('analysis record required')
 code=regular(root,analysis['path']);h=analysis['sha256']
 if type(h)is not str or re.fullmatch('[0-9A-Fa-f]{64}',h)is None or hashlib.sha256(code.read_bytes()).hexdigest()!=h.casefold():raise V('wrong declared primary code SHA')
 if not isinstance(m['command'],list)or not m['command']or any(type(v)is not str for v in m['command']):raise V('command list ofstrings required')
 return{'passed':True,'scope':'declared provenance and local primary code identity; arbitrary execution/regeneration not authenticated'}

def trusted_preflight():
 root=Path(__file__).absolute().parent.parent
 for q in[root,*root.parents]:
  if q.is_symlink():raise RuntimeError('trusted root ancestor symlink')
 root=root.resolve(strict=True)
 def payload(relative):
  try:return regular(root,relative)
  except V as e:raise RuntimeError('trusted payload path failure '+relative)from e
 p=payload('private/TRUSTED_PAYLOAD.json');raw=p.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=TRUSTED_MANIFEST_SHA256:raise RuntimeError('trusted payload manifest mismatch')
 for z in core.loads(raw)['files']:
  p=payload(z['path'])
  if p.stat().st_size!=z['bytes']or hashlib.sha256(p.read_bytes()).hexdigest()!=z['sha256']:raise RuntimeError('trusted payload bytes mismatch '+z['path'])

def grade(dest):
 trusted_preflight();spec=core.load(HERE/'scoring_spec.json');schema=core.load(HERE.parent/'public/answer_schema.json')['answer_json'];goldroot=HERE/spec['gold_dir'];goldanswer=data_json(goldroot/'answer.json');core.finite_tree(goldanswer);core.schema_check(goldanswer,schema);axes=core.load(goldroot/'matrix_axes.json')
 try:
  root=submission_root(dest);answer=data_json(regular(root,'answer.json'));core.finite_tree(answer);core.schema_check(answer,schema)
 except V as e:return{'score':0.,'reward':0.,'accepted':False,'full_binary':0,'groups':[],'errors':{'submission':str(e)}}
 try:gate=provenance(root,core.load(HERE.parent/'public/input_index.json'))
 except V as e:gate={'passed':False,'error':str(e)}
 gold=parse_tables(goldroot,spec,axes)
 try:actual=parse_tables(root,spec,axes)
 except V as e:return{'score':0.,'reward':0.,'accepted':False,'full_binary':0,'groups':[],'errors':{'submission':str(e)},'provenance_interface':gate}
 groups=[]
 for g in spec['groups']:
  checks=[core.equal(answer[k],goldanswer[k],spec['atol'],spec['rtol'])for k in g['json_fields']]
  for c in g['table_components']:
   a=actual[c['file']];b=gold[c['file']];checks.append(a['size']==b['size']if a['kind']=='big'else set(a['rows'])==set(b['rows']))
   checks.extend(column_equal(a,b,k,spec['atol'],spec['rtol'])for k in c['columns'])
  if g['name']=='full_R_C_views_and_support':checks.extend(column_equal(actual['relative_views.tsv'],gold['relative_views.tsv'],k,spec['atol'],spec['rtol'])for k in['view_R','view_C','diagnostic_global_centered'])
  groups.append({'name':g['name'],'weight':g['weight'],'passed':all(checks),'checks':len(checks),'passed_checks':sum(checks)})
 science=all(g['passed']for g in groups);accepted=science and gate['passed']
 return{'score':round(sum(g['weight']for g in groups if g['passed']),12),'reward':float(accepted),'accepted':accepted,'full_binary':int(accepted),'scientific_full_pass':science,'groups':groups,'errors':{},'provenance_interface':gate,'scope':'bounded relative profiles and matched-plex descriptive tissue effects/rank stability; no clinical/population effect, absolute calibration or independent validation','unscored':['preferred prose','code execution truth','native isolation']}
if __name__=='__main__':
 if len(sys.argv)!=2:raise RuntimeError('usage grade.py SUBMISSION_ROOT')
 print(json.dumps(grade(Path(sys.argv[1])),allow_nan=False))
