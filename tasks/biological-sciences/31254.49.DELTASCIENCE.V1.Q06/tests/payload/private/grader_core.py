"""Shared serialization/comparison implementation; task-local specs define science.

No points for files, prose, a copied script, or unscored ancillary columns.
Run a copied task-local grade.py with the submitted directory as its argument.
"""
import csv,json,math,sys
from pathlib import Path
from decimal import Decimal,InvalidOperation

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
class ValidationError(ValueError):
 pass
HERE=Path(__file__).resolve().parent
def reject_constant(s):raise ValidationError('nonfinite JSON literal '+s)
def unique_pairs(items):
 result={}
 for key,value in items:
  if key in result:raise ValidationError('duplicate JSON key '+key)
  result[key]=value
 return result
def loads(s):
 try:return json.loads(s,object_pairs_hook=unique_pairs,parse_constant=reject_constant)
 except json.JSONDecodeError as e:raise ValidationError('malformed JSON')from e
def load(p):return loads(p.read_text(encoding='utf-8'))
def finite_tree(x):
 if isinstance(x,float) and not math.isfinite(x):raise ValidationError('nonfinite numeric value')
 if isinstance(x,dict):
  for v in x.values():finite_tree(v)
 if isinstance(x,list):
  for v in x:finite_tree(v)
def finite_numeric(x):
 # Every Python integer is exact and finite; never float-coerce a count.
 return type(x)is int or (type(x)is float and math.isfinite(x))
def schema_check(x,s):
 if 'anyOf'in s:
  for branch in s['anyOf']:
   try:schema_check(x,branch)
   except ValidationError:continue
   else:return
  raise ValidationError('outside nullable numeric alternatives')
 typ=s.get('type')
 if typ=='null':
  if x is not None:raise ValidationError('expected null')
  return
 if isinstance(typ,list):
  if x is None and 'null'in typ:return
  numeric=[t for t in typ if t!='null']
  if len(numeric)!=1:raise RuntimeError('unsupported trusted schema union')
  return schema_check(x,{**s,'type':numeric[0]})
 if typ=='object':
  if not isinstance(x,dict):raise ValidationError('expected JSON object')
  if not set(s.get('required',[]))<=set(x):raise ValidationError('missing required JSON field')
  props=s.get('properties',{});additional=s.get('additionalProperties',True)
  for k,v in x.items():
   if k in props:schema_check(v,props[k])
   elif additional is False:raise ValidationError('unknown JSON field '+k)
   elif isinstance(additional,dict):schema_check(v,additional)
 elif typ=='array':
  if not isinstance(x,list):raise ValidationError('expected array')
  if len(x)<s.get('minItems',0) or len(x)>s.get('maxItems',float('inf')):raise ValidationError('array length')
  for v in x:schema_check(v,s.get('items',{}))
 elif typ=='boolean':
  if type(x) is not bool:raise ValidationError('expected boolean')
 elif typ in {'integer','number'}:
  if not finite_numeric(x):raise ValidationError('expected finite number, not bool')
  if typ=='integer' and x!=int(x):raise ValidationError('noninteger count')
  if x<s.get('minimum',-float('inf')):raise ValidationError('below minimum')
 elif typ=='string' and not isinstance(x,str):raise ValidationError('expected string')
 if 'enum' in s and x not in s['enum']:raise ValidationError('outside enum')
def canon_set(x):
 if not isinstance(x,list):raise ValidationError('expected list')
 def numeric_canonical(v):
  if type(v) is float and math.isfinite(v) and v==int(v):return int(v)
  if isinstance(v,list):return [numeric_canonical(w) for w in v]
  if isinstance(v,dict):return {k:numeric_canonical(w) for k,w in v.items()}
  return v
 values=[json.dumps(numeric_canonical(v),sort_keys=True,separators=(',',':')) for v in x]
 if len(set(values))!=len(values):raise ValidationError('duplicate list member')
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
 if type(expected) is int:return finite_numeric(actual) and actual==expected and (type(actual)is int or actual.is_integer())
 if type(expected) is float:
  if not finite_numeric(actual):return False
  if type(actual)is int:
   try:actual=float(actual)
   except OverflowError:return False
  return math.isfinite(actual) and abs(actual-expected)<=atol+rtol*abs(expected)
 return type(actual)==type(expected) and actual==expected
def parse_cell(text,typ):
 if typ=='string':return text
 if typ=='boolean':
  value=text.strip().casefold()
  if value in {'true','t','1'}:return True
  if value in {'false','f','0'}:return False
  raise ValidationError('invalid tabular boolean')
 if typ=='json':
  result=loads(text);finite_tree(result);return result
 if text.strip() in {'NA','null',''}:return None
 try:value=Decimal(text.strip())
 except InvalidOperation:raise ValidationError('invalid tabular numeric')
 if not value.is_finite():raise ValidationError('nonfinite tabular number')
 if typ=='integer':
  if value!=value.to_integral_value():raise ValidationError('noninteger tabular count')
  return int(value)
 value=float(value)
 if not math.isfinite(value):raise ValidationError('overflowing tabular number')
 return value
def table(p,spec):
 with p.open(encoding='utf-8',newline='') as handle:
  reader=csv.reader(handle,delimiter='\t');header=next(reader)
  if len(header)!=len(set(header)):raise ValidationError('duplicate TSV header')
  if not set(spec['types'])<=set(header):raise ValidationError('missing TSV column')
  result={};order=[]
  for cells in reader:
   if not cells:continue
   if len(cells)!=len(header):raise ValidationError('irregular TSV row')
   raw=dict(zip(header,cells));row={k:parse_cell(raw[k],typ) for k,typ in spec['types'].items()};key=tuple(row[k] for k in spec['key'])
   if key in result:raise ValidationError('duplicate TSV key')
   result[key]=row;order.append(key)
 return result,order
