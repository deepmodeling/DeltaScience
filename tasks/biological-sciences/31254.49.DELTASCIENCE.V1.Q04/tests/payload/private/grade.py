"""Shared serialization/comparison implementation; task-local specs define science.

No points for files, prose, a copied script, or unscored ancillary columns.
Run a copied task-local grade.py with the submitted directory as its argument.
"""
import csv,json,math,sys
from pathlib import Path
from decimal import Decimal,InvalidOperation

HERE=Path(__file__).resolve().parent
def reject_constant(s):raise ValueError('nonfinite JSON literal '+s)
def unique_pairs(items):
 result={}
 for key,value in items:
  if key in result:raise ValueError('duplicate JSON key '+key)
  result[key]=value
 return result
def loads(s):return json.loads(s,object_pairs_hook=unique_pairs,parse_constant=reject_constant)
def load(p):return loads(p.read_text(encoding='utf-8'))
def finite_tree(x):
 if isinstance(x,float) and not math.isfinite(x):raise ValueError('nonfinite numeric value')
 if isinstance(x,dict):
  for v in x.values():finite_tree(v)
 if isinstance(x,list):
  for v in x:finite_tree(v)
def schema_check(x,s):
 typ=s.get('type')
 if typ=='object':
  if not isinstance(x,dict):raise ValueError('expected JSON object')
  if not set(s.get('required',[]))<=set(x):raise ValueError('missing required JSON field')
  props=s.get('properties',{});additional=s.get('additionalProperties',True)
  for k,v in x.items():
   if k in props:schema_check(v,props[k])
   elif additional is False:raise ValueError('unknown JSON field '+k)
   elif isinstance(additional,dict):schema_check(v,additional)
 elif typ=='array':
  if not isinstance(x,list):raise ValueError('expected array')
  if len(x)<s.get('minItems',0) or len(x)>s.get('maxItems',float('inf')):raise ValueError('array length')
  for v in x:schema_check(v,s.get('items',{}))
 elif typ=='boolean':
  if type(x) is not bool:raise ValueError('expected boolean')
 elif typ in {'integer','number'}:
  if type(x) not in {int,float} or not math.isfinite(x):raise ValueError('expected finite number, not bool')
  if typ=='integer' and x!=int(x):raise ValueError('noninteger count')
  if x<s.get('minimum',-float('inf')):raise ValueError('below minimum')
 elif typ=='string' and not isinstance(x,str):raise ValueError('expected string')
 if 'enum' in s and x not in s['enum']:raise ValueError('outside enum')
def canon_set(x):
 if not isinstance(x,list):raise ValueError('expected list')
 def numeric_canonical(v):
  if type(v) is float and math.isfinite(v) and v==int(v):return int(v)
  if isinstance(v,list):return [numeric_canonical(w) for w in v]
  if isinstance(v,dict):return {k:numeric_canonical(w) for k,w in v.items()}
  return v
 values=[json.dumps(numeric_canonical(v),sort_keys=True,separators=(',',':')) for v in x]
 if len(set(values))!=len(values):raise ValueError('duplicate list member')
 return sorted(values)
def equal(actual,expected,atol,rtol,path='',unordered_paths=()):
 if path in unordered_paths:
  # Membership-only integer/coordinate collections have no public ordering rule.
  finite_tree(actual)
  if any(type(v) is bool for v in actual):return False
  return canon_set(actual)==canon_set(expected)
 if isinstance(expected,dict):
  closed_maps={'contig_lengths','cause_counts','complete_regions_per_manipulation','repeat_consistent_regions_per_manipulation','reciprocal_chromosome_counts','factors_A','factors_B'}
  return isinstance(actual,dict) and (path not in closed_maps or set(actual)==set(expected)) and all(k in actual and equal(actual[k],v,atol,rtol,path+'.'+k,unordered_paths) for k,v in expected.items())
 if isinstance(expected,list):
  return isinstance(actual,list) and len(actual)==len(expected) and all(equal(a,b,atol,rtol,path+f'[{i}]',unordered_paths) for i,(a,b) in enumerate(zip(actual,expected)))
 if type(expected) is bool:return type(actual) is bool and actual==expected
 if type(expected) is int:return type(actual) in {int,float} and math.isfinite(actual) and actual==expected and actual==int(actual)
 if type(expected) is float:return type(actual) in {int,float} and math.isfinite(actual) and abs(actual-expected)<=atol+rtol*abs(expected)
 return type(actual)==type(expected) and actual==expected
def parse_cell(text,typ):
 if typ=='string':return text
 if typ=='boolean':
  value=text.strip().casefold()
  if value in {'true','t','1'}:return True
  if value in {'false','f','0'}:return False
  raise ValueError('invalid tabular boolean')
 if typ=='json':
  result=loads(text);finite_tree(result);return result
 if text.strip() in {'NA','null',''}:return None
 try:value=Decimal(text.strip())
 except InvalidOperation:raise ValueError('invalid tabular numeric')
 if not value.is_finite():raise ValueError('nonfinite tabular number')
 if typ=='integer':
  if value!=value.to_integral_value():raise ValueError('noninteger tabular count')
  return int(value)
 value=float(value)
 if not math.isfinite(value):raise ValueError('overflowing tabular number')
 return value
def table(p,spec):
 with p.open(encoding='utf-8',newline='') as handle:
  reader=csv.reader(handle,delimiter='\t');header=next(reader)
  if len(header)!=len(set(header)):raise ValueError('duplicate TSV header')
  if not set(spec['types'])<=set(header):raise ValueError('missing TSV column')
  result={};order=[]
  for cells in reader:
   if not cells:continue
   if len(cells)!=len(header):raise ValueError('irregular TSV row')
   raw=dict(zip(header,cells));row={k:parse_cell(raw[k],typ) for k,typ in spec['types'].items()};key=tuple(row[k] for k in spec['key'])
   if key in result:raise ValueError('duplicate TSV key')
   result[key]=row;order.append(key)
 return result,order
def grade(submitted):
 spec=load(HERE/'scoring_spec.json');schema=load(HERE.parent/'public/answer_schema.json')['answer_json'];gold_dir=HERE/spec['gold_dir'];expected=load(gold_dir/'answer.json');results=[];errors={}
 try:
  actual=load(submitted/'answer.json');finite_tree(actual);schema_check(actual,schema)
 except Exception as e:actual=None;errors['answer.json']=str(e)
 parsed={}
 for name,tspec in spec['tables'].items():
  try:parsed[name]=(table(submitted/name,tspec),table(gold_dir/name,tspec))
  except Exception as e:errors[name]=str(e)
 for group in spec['groups']:
  checks=[]
  for field in group.get('json_fields',[]):
   if actual is None:checks.append(False);continue
   a=actual.get(field);b=expected[field]
   if field=='quadrants' and isinstance(a,list):
    try:
     keyed={v['quadrant']:v for v in a}
     checks.append(len(keyed)==len(a)==len(b) and all(equal(keyed.get(v['quadrant']),v,spec['atol'],spec['rtol']) for v in b));continue
    except Exception:checks.append(False);continue
   try:checks.append(equal(a,b,spec['atol'],spec['rtol'],field,spec.get('unordered_json_fields',[])))
   except Exception:checks.append(False)
  for component in group.get('table_components',[]):
   name=component['file']
   if name not in parsed:checks.append(False);continue
   (a,ao),(b,bo)=parsed[name];tspec=spec['tables'][name]
   checks.append(set(a)==set(b))
   if tspec.get('ranked'):checks.append(ao==bo)
   for col in component['columns']:
    ok=set(a)==set(b)
    for key in b:
     if key not in a:ok=False;break
     av,bv=a[key][col],b[key][col]
     aliases=tspec.get('value_aliases',{}).get(col,{})
     if isinstance(av,str) and aliases:av=aliases.get(av.strip().casefold(),av)
     if not equal(av,bv,spec['atol'],spec['rtol'],col,tspec.get('unordered_columns',[])):ok=False;break
    checks.append(ok)
  passed=bool(checks) and all(checks);results.append(dict(name=group['name'],weight=group['weight'],passed=passed,checks=len(checks),passed_checks=sum(checks)))
 score=sum(r['weight'] for r in results if r['passed']);reward=float(all(r['passed'] for r in results))
 return dict(score=round(score,12),reward=reward,groups=results,errors=errors,unscored={'analysis_or_equivalent':'reproduction separate','review.md':'numeric evidence and claims scored through schema; independent scientific review separate'})
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('usage: python grade.py SUBMISSION_DIRECTORY')
  print(json.dumps(grade(Path(sys.argv[1])),allow_nan=False))
 except Exception as e:print(json.dumps({'score':0.0,'reward':0.0,'fatal_error':str(e)}))
