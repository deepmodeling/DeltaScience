#!/usr/bin/env python3
"""Prospective fact-local claims; original equations/thresholds remain private."""
from __future__ import annotations
import sys,pathlib,json,math,argparse,csv,zipfile
sys.path.insert(0,str(pathlib.Path(__file__).parent/'reference_resources'))
import original_scientific as old
from input_budget import check_npz_budget
from integrity_adapter import apply as apply_integrity
import numpy as np
from scipy.spatial import cKDTree

class Evaluator(old.Evaluator):
 def __init__(self,submission,qa_mode=False):
  super().__init__(submission,qa_mode);self.diagnostics={};self.mode_cache={};self.actual_geometry={}
 def record(self,check_id,points,earned,code,observed,expected,next_check,dependencies=()):
  # Qualification is implemented at actual field/condition consumers, never
  # by a parent's aggregate score. Old signature retained for identity audit.
  self.results[check_id]=old.CheckResult(check_id,points,earned,code,observed,expected,next_check,[])
 def load_bundle(self):
  errors=[]
  for name,attr in [('run_manifest.json','manifest'),('relations.json','relations')]:
   try:
    value=json.loads((self.submission/name).read_text());assert isinstance(value,dict);setattr(self,attr,value)
   except (OSError,ValueError,TypeError,AssertionError) as exc:errors.append(name+':'+type(exc).__name__)
  try:
   with (self.submission/'shear_moduli.csv').open(newline='') as stream:
    reader=csv.DictReader(stream);self.csv_rows=list(reader)
    if tuple(reader.fieldnames or ())!=old.CSV_COLUMNS:errors.append('CSV_COLUMNS')
  except (OSError,ValueError,TypeError) as exc:errors.append('shear_moduli.csv:'+type(exc).__name__)
  check_npz_budget(self.submission/'response_states.npz',self.submission)
  try:
   p=self.submission/'response_states.npz'
   self.npz=np.load(p,allow_pickle=False)
   if not isinstance(self.npz,np.lib.npyio.NpzFile):self.npz=None;errors.append('response_states.npz:not_archive')
  except (OSError,ValueError,TypeError,EOFError,zipfile.BadZipFile) as exc:errors.append('response_states.npz:'+type(exc).__name__)
  return not errors,errors
 def put(self,cid,points,fractions,details):
  earned=points*math.fsum(fractions)/len(fractions) if fractions else 0.
  self.record(cid,points,earned,'PASS' if all(v==1 for v in fractions) else 'LOCAL_CLAIM_INVALID',details,'source-bound actual claim','inspect only recorded consumers')
 def semantic_lineage(self):
  manifest=self.manifest if isinstance(self.manifest,dict) else {}
  explicit_conflicts=[]
  if 'potential_id' in manifest and manifest['potential_id']!='c2lj-xc2p5-v1':explicit_conflicts.append('potential_id')
  if 'units' in manifest and manifest['units']!=old.EXPECTED_UNITS:explicit_conflicts.append('units')
  self.physical_model_supported=not explicit_conflicts
  run=manifest.get('run_id');campaign=False
  try:campaign=bool(isinstance(run,str) and run and self.npz['run_id'].shape==(1,) and str(self.npz['run_id'][0])==run and self.npz['schema_version'].shape==(1,) and str(self.npz['schema_version'][0])=='1.0')
  except (KeyError,TypeError,ValueError,AttributeError):pass
  self.state_report_joins={};detail=[]
  declarations=manifest.get('conditions',[])
  if not isinstance(declarations,list):declarations=[]
  for spec in self.specs:
   cid=spec['id'];matches=[r for r in self.csv_rows if isinstance(r,dict) and r.get('condition_id')==cid];decl=[d for d in declarations if isinstance(d,dict) and d.get('condition_id')==cid];ok=False;actual=None
   try:
    actual=old.canonical_state_id(self.npz[cid+'__positions'],self.npz[cid+'__types'],self.npz[cid+'__box'])
    ok=bool(campaign and len(matches)==len(decl)==1 and matches[0].get('state_id')==actual and decl[0].get('state_id')==actual)
   except (KeyError,TypeError,ValueError,AttributeError):pass
   self.state_report_joins[cid]=ok;detail.append({'condition':cid,'actual_state_id':actual,'terminal_state_join':ok})
  self.relation_campaign_supported=bool(campaign and isinstance(self.relations,dict) and self.relations.get('run_id')==run and self.relations.get('schema_version')=='1.0')
  self.diagnostics['semantic_lineage']={'physical_model_supported':self.physical_model_supported,'explicit_physical_conflicts':explicit_conflicts,'campaign_join':campaign,'conditions':detail,'relation_campaign_join':self.relation_campaign_supported,'scope':'Contradictory physical model/units qualify actual model consumers; state/campaign joins qualify only their reported claims. Whole-file digest/order defects remain mechanical when native meaning is independently unambiguous.'}
 def reported_state_supported(self,cid):
  return self.state_report_joins.get(cid,False)

 def geometry(self):
  fractions=[];details=[];self.states={}
  for spec in self.specs:
   cid=spec['id'];state={};reason=[]
   if self.npz is not None:
    for key in ['positions','types','box','clamped_xz','clamped_xy','xi_xz','xi_xy','q_xz','q_xy']:
     try:state[key]=self.npz[cid+'__'+key]
     except (KeyError,ValueError,TypeError):pass
   x=state.get('positions');t=state.get('types');n=spec['N'];dims=np.array(spec['dims'])
   xyz=isinstance(x,np.ndarray) and x.shape==(n,3) and x.dtype==np.float64 and np.isfinite(x).all()
   type_domain=isinstance(t,np.ndarray) and t.shape==(n,) and np.issubdtype(t.dtype,np.signedinteger) and np.isin(t,[1,2]).all()
   composition=bool(xyz and type_domain and (t==1).sum()==spec['small'] and (t==2).sum()==spec['large'])
   box=state.get('box');box_valid=isinstance(box,np.ndarray) and box.shape==(3,2) and box.dtype==np.float64 and np.isfinite(box).all() and bool(np.all(box[:,1]>box[:,0])) and bool(np.all(box[:,0]==0.))
   if box_valid:
    volume=math.prod(map(float,box[:,1]-box[:,0]));box_valid=math.isfinite(volume) and volume>0.
   containment=bool(xyz and box_valid and np.all(x>=box[:,0]-1e-10) and np.all(x<=box[:,1]+1e-10))
   padding=bool(containment and np.all(x.min(axis=0)-box[:,0]<=1.+1e-10) and np.all(box[:,1]-x.max(axis=0)<=1.+1e-10))
   connected=False;overlap=False;geometry_error=None
   if xyz and type_domain:
    try:
     pairs=cKDTree(x).query_pairs(.77,output_type='ndarray')
     overlap=not len(pairs) or bool(np.all(np.linalg.norm(x[pairs[:,1]]-x[pairs[:,0]],axis=1)>=.55*old.pair_sigma(t[pairs[:,0]],t[pairs[:,1]])))
     active=cKDTree(x).query_pairs(3.5,output_type='ndarray')
     if len(active):
      active=active[np.linalg.norm(x[active[:,1]]-x[active[:,0]],axis=1)<2.5*old.pair_sigma(t[active[:,0]],t[active[:,1]])]
     parent=np.arange(n)
     def root(i):
      while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
      return i
     for i,j in active:
      ri,rj=root(int(i)),root(int(j))
      if ri!=rj:parent[ri]=rj
     connected=len({root(i) for i in range(n)})==1
    except (ValueError,OverflowError,FloatingPointError) as exc:
     overlap=False;connected=False;geometry_error=type(exc).__name__+':'+str(exc)
   geometry_ok=bool(containment and padding and connected)
   length_join=False
   if box_valid:
    try:
     dims=box[:,1]-box[:,0];row=self.csv_map()[cid];condition=next(v for v in self.manifest['conditions'] if v['condition_id']==cid)
     values=np.array([[float(obj[k]) for k in ('Lx','Ly','Lz')] for obj in (row,condition)])
     length_join=bool(np.isfinite(values).all() and np.allclose(values,dims[None,:],rtol=0,atol=1e-10) and abs(float(row['ratio_Lx_Lz'])-dims[0]/dims[2])<=1e-10 and int(row['N'])==n and condition['N']==n)
    except (KeyError,TypeError,ValueError,StopIteration):pass
   physical=getattr(self,'physical_model_supported',True)
   fractions.extend(map(float,[composition,geometry_ok and length_join and physical,overlap and physical]))
   self.diagnostics[cid]={'array_schema_valid':bool(xyz and type_domain),'actual_box_valid':bool(box_valid),'contained':containment,'face_padding_le_clamp_thickness':padding,'interaction_graph_connected':connected,'declared_actual_lengths_join':length_join,'geometry_error':geometry_error}
   if geometry_ok:
    self.actual_geometry[cid]={'box':box,'dims':box[:,1]-box[:,0],'volume':float(np.prod(box[:,1]-box[:,0]))}
   # A wrong box/hash companion cannot erase independently usable coordinates.
   # Correct N/composition and nonsingular physical pair domain qualify operators.
   if composition and overlap and getattr(self,'physical_model_supported',True):self.states[cid]=state
   details.append({'condition':cid,'composition':composition,'actual_geometry':geometry_ok,'pair_admissibility':overlap,'actual_operator_input_available':cid in self.states})
  self.put('process.state_realization',12,fractions,details)
 def force(self):
  fractions=[];details=[]
  for spec in self.specs:
   cid=spec['id'];s=self.states.get(cid);rms=None;ok=False
   if s is not None:
    _,f=old.energy_forces(s['positions'],s['types']);rms=float(np.sqrt(np.mean(f*f)));ok=math.isfinite(rms) and rms<=1e-5
   fractions.append(float(ok));details.append({'condition':cid,'force_component_RMS':rms,'criterion':1e-5,'valid':ok})
  self.put('process.equilibrium_stability',8,fractions,details)
 def operators(self):
  xis=[];solves=[];dx=[];dq=[]
  for spec in self.specs:
   cid=spec['id'];s=self.states.get(cid)
   for mode,axis in [('xz',2),('xy',1)]:
    xi_ok=q_ok=False;xi_error=q_error=None;cache={}
    if s is not None and cid in self.actual_geometry:
     x=s['positions'];box=self.actual_geometry[cid]['box'];mask=np.repeat(((x[:,axis]<=box[axis,0]+1.)|(x[:,axis]>=box[axis,1]-1.))[:,None],3,axis=1);free=~mask
     xi=old.reconstruct_xi(x,s['types'],mode);xi[mask]=0.;cache.update(xi=xi,mask=mask)
     scale=max(1.,float(np.linalg.norm(xi[free])));submitted=s.get('xi_'+mode);q=s.get('q_'+mode)
     if isinstance(submitted,np.ndarray) and submitted.shape==x.shape and submitted.dtype==np.float64 and np.isfinite(submitted).all():
      xi_error=float(np.linalg.norm((submitted-xi)[free]))/scale;xi_ok=bool(free.any()) and xi_error<=5e-3 and bool(np.all(submitted[mask]==0.))
     if isinstance(q,np.ndarray) and q.shape==x.shape and q.dtype==np.float64 and np.isfinite(q).all():
      hq=old.reconstruct_hq(x,s['types'],q);unmasked=hq.copy();hq[mask]=0.;cache.update(q=q,hq=hq,unmasked_hq=unmasked)
      q_error=float(np.linalg.norm((hq-xi)[free]))/scale;q_ok=bool(free.any()) and q_error<=5e-3 and bool(np.all(q[mask]==0.))
      cache['clamp_valid']=bool(free.any()) and bool(np.all(q[mask]==0.))
     actualmask=s.get('clamped_'+mode);self.diagnostics[cid]['declared_mask_'+mode]=bool(isinstance(actualmask,np.ndarray) and actualmask.dtype==np.bool_ and np.array_equal(actualmask,mask))
     xi_ok=xi_ok and self.diagnostics[cid]['declared_mask_'+mode];q_ok=q_ok and self.diagnostics[cid]['declared_mask_'+mode]
     cache['clamp_valid']=cache.get('clamp_valid',False) and self.diagnostics[cid]['declared_mask_'+mode]
    cache['response_valid']=bool(q_ok)
    self.mode_cache[(cid,mode)]=cache
    xis.append(float(xi_ok));solves.append(float(q_ok));dx.append({'condition':cid,'mode':mode,'relative_residual':xi_error,'valid':xi_ok});dq.append({'condition':cid,'mode':mode,'relative_residual':q_error,'valid':q_ok,'does_not_consume_submitted_Xi':True})
  self.put('process.response_causality',10,xis,dx);self.put('process.hessian_response',10,solves,dq)
 def scalar_cache(self):
  for spec in self.specs:
   cid=spec['id'];s=self.states.get(cid)
   for mode in old.MODES:
    cache=self.mode_cache.get((cid,mode),{})
    if s is not None:
     born=old.reconstruct_born(s['positions'],s['types'],mode)
     if math.isfinite(born):self.cache[(cid,mode,'B')]=float(born)
     if cache.get('response_valid') and 'q' in cache and cache.get('clamp_valid'):
      correction=float(np.sum(cache['xi']*cache['q']))
      if math.isfinite(correction):
       self.cache[(cid,mode,'C')]=correction;mu=(float(born)-correction)/self.actual_geometry[cid]['volume']
       if math.isfinite(mu):self.cache[(cid,mode,'mu')]=mu
 def quantitative(self,check_id,column,weight):
  fractions=[];details=[];rows=self.csv_map()
  for spec in self.specs:
   cid=spec['id'];row=rows.get(cid,{})
   for mode in old.MODES:
    ref=self.cache.get((cid,mode,column));fraction=0.;diag={'condition':cid,'mode':mode,'missing_actual_consumer':ref is None}
    if ref is not None and self.reported_state_supported(cid):
     try:
      observed=float(row[column+'_'+mode])
      if math.isfinite(observed):fraction,extra=old.numeric_fraction(observed,ref);diag.update(extra)
     except (ValueError,TypeError,KeyError,OverflowError):pass
    fractions.append(fraction);details.append(diag)
  self.put(check_id,weight,fractions,details)
 def nonaffine_declarations(self,mode):
  """Original booleans describe submitted rows; native values bound their truth.

  Native near-zero ambiguity uses the existing curvature slack, not a new
  minimisation/response criterion. CSV truth follows its submitted numbers.
  """
  flags=('all_correction_nonnegative','all_mu_not_above_born')
  report=self.relation_map().get(mode,{})
  if not isinstance(report,dict):return False,{'reason':'RELATION_RECORD_NOT_OBJECT'}
  declared=[report.get(k) for k in flags]
  if not all(type(v) is bool for v in declared):
   return False,{'reason':'MISSING_OR_NON_BOOLEAN_RELATION','declared':declared}
  rows=self.csv_map();submitted=[[],[]];native=[[],[]];tolerances=[]
  try:
   for spec in self.specs:
    cid=spec['id'];r=rows[cid];volume=self.actual_geometry[cid]['volume']
    b,c,m=[float(r[k+'_'+mode]) for k in ('B','C','mu')]
    if volume<=0 or not all(math.isfinite(v) for v in (b,c,m)):
     raise ValueError('nonfinite submitted relation operands')
    submitted[0].append(c);submitted[1].append(b-m*volume)
    cache=self.mode_cache[(cid,mode)]
    if not cache.get('response_valid') or not self.reported_state_supported(cid):continue
    q=cache['q'];hq=cache['unmasked_hq'];slack=1e-7*max(1.,float(np.linalg.norm(q))*float(np.linalg.norm(hq)))
    B,C,mu=[self.cache[(cid,mode,k)] for k in ('B','C','mu')]
    if not all(math.isfinite(v) for v in (B,C,mu,slack)):
     raise ValueError('nonfinite native relation operands')
    native[0].append(C);native[1].append(B-mu*volume);tolerances.append(slack)
  except (ValueError,KeyError,TypeError,OverflowError):
   return False,{'reason':'MISSING_REPLAY_OR_SUBMITTED_RELATION_OPERANDS'}
  diagnostics={};ok=True
  for key,flag,values,actual in zip(flags,declared,submitted,native):
   observed_truth=all(v>=0 for v in values)
   if any(v < -t for v,t in zip(actual,tolerances)):allowed={False}
   elif len(actual)==len(self.specs) and all(v > t for v,t in zip(actual,tolerances)):allowed={True}
   else:allowed={False,True}
   valid=flag==observed_truth and flag in allowed;ok=ok and valid
   diagnostics[key]={'qualified_native_conditions':len(actual),'declared':flag,'submitted_rows_truth':observed_truth,'native_allowed_truth':sorted(allowed),'valid':valid}
  return ok,diagnostics
 def directional_stability(self):
  fractions=[];details=[]
  flags={mode:self.nonaffine_declarations(mode) for mode in old.MODES}
  for spec in self.specs:
   cid=spec['id']
   for mode in old.MODES:
    cache=self.mode_cache.get((cid,mode),{});ok=False;curvature=slack=None
    if cache.get('response_valid') and 'q' in cache and cache.get('clamp_valid'):
     q=cache['q'];hq=cache['unmasked_hq'];curvature=float(np.sum(q*hq));slack=1e-7*max(1.,float(np.linalg.norm(q))*float(np.linalg.norm(hq)));ok=math.isfinite(curvature) and curvature>=-slack
    declared_ok,flag_detail=flags[mode]
    fractions.append(float(ok and declared_ok and self.reported_state_supported(cid) and self.relation_campaign_supported));details.append({'condition':cid,'mode':mode,'qHq':curvature,'original_slack':slack,'native_curvature_valid':ok,'declaration_valid':declared_ok,'declarations':flag_detail,'valid':bool(ok and declared_ok)})
  self.diagnostics['nonaffine_declaration_validation']={m:{'valid':v[0],'details':v[1]} for m,v in flags.items()}
  self.put('relational.nonaffine',8,fractions,details)
 def endpoints(self):
  records=self.relation_map();fractions=[];details=[];ordered=sorted(self.specs,key=lambda s:self.actual_geometry[s['id']]['dims'][0]/self.actual_geometry[s['id']]['dims'][2]) if len(self.actual_geometry)==len(self.specs) else []
  for mode in old.MODES:
   low=self.cache.get((ordered[0]['id'],mode,'mu')) if ordered else None;high=self.cache.get((ordered[-1]['id'],mode,'mu')) if ordered else None;fraction=0.;diag={'mode':mode,'consumes_only_endpoint_conditions':[ordered[0]['id'],ordered[-1]['id']] if ordered else [],'actual_geometry_order_available':bool(ordered)}
   if low is not None and high is not None and high!=0. and self.relation_campaign_supported and all(self.reported_state_supported(c['id']) for c in (ordered[0],ordered[-1])):
    reference=(high-low)/abs(high)
    try:
     observed=float(records.get(mode,{}).get('endpoint_fractional_change'));error=abs(observed-reference);scale=1e-6+5e-3*abs(reference)
     if math.isfinite(observed) and math.isfinite(reference):fraction=1. if error<=scale else 1./(1.+(error/scale)**2)
     diag.update(reference=reference,observed=observed if math.isfinite(observed) else None)
    except (ValueError,TypeError,OverflowError):pass
   fractions.append(fraction);details.append(diag)
  self.put('relational.endpoints',8,fractions,details)
 def validated_mu_rows(self,mode):
  if not self.relation_campaign_supported or any(not self.reported_state_supported(s['id']) or s['id'] not in self.actual_geometry or (s['id'],mode,'mu') not in self.cache for s in self.specs):return []
  return sorted(((self.actual_geometry[s['id']]['dims'][0]/self.actual_geometry[s['id']]['dims'][2],float(self.cache[(s['id'],mode,'mu')])) for s in self.specs),key=lambda row:row[0])
 def evaluate(self):
  self.check_identity();identity=self.results.pop('process.identity_lineage');self.diagnostics['identity_lineage']=identity.as_dict();self.diagnostics['identity_lineage']['max_points']=0.;self.diagnostics['identity_lineage']['earned_points']=0.
  self.semantic_lineage();self.geometry();self.force();self.operators();self.scalar_cache()
  self.quantitative('quantitative.born','B',10);self.quantitative('quantitative.correction','C',10);self.quantitative('quantitative.modulus','mu',16)
  self.directional_stability();self.check_ordering();self.endpoints()
  ordered=['process.state_realization','process.equilibrium_stability','process.response_causality','process.hessian_response','quantitative.born','quantitative.correction','quantitative.modulus','relational.nonaffine','relational.ordering','relational.endpoints']
  raw=math.fsum(self.results[k].earned for k in ordered)
  report={'task_id':'31254.49.DELTASCIENCE.V1.CWQ.3','integrity_status':'INTEGRITY_PASS','integrity_reasons':[],'scientific_raw_points':raw,'weighted_raw_points':raw,'final_points':raw,'max_points':100.,'checks':[self.results[k].as_dict() for k in ordered],'diagnostic_only':self.diagnostics,'dependency_invalidations':[],'scientific_path_certified':False}
  return apply_integrity(report,self.submission,__file__)

def main():
 p=argparse.ArgumentParser();p.add_argument('submission',nargs='?',default='/workspace/outputs');p.add_argument('--qa-mode',action='store_true',help=argparse.SUPPRESS);a=p.parse_args()
 report=Evaluator(pathlib.Path(a.submission),a.qa_mode).evaluate()
 def safe(value):
  if isinstance(value,(float,np.floating)) and not math.isfinite(value):return None
  if isinstance(value,dict):return {k:safe(v) for k,v in value.items()}
  if isinstance(value,(list,tuple)):return [safe(v) for v in value]
  return value
 print(json.dumps(safe(report),allow_nan=False));return 0
if __name__=='__main__':raise SystemExit(main())
