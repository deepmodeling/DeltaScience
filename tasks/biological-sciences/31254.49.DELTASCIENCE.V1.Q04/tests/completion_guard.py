"""Deliverable gate. It does not claim isolated regeneration of arbitrary code."""
from pathlib import Path
import ast
import json

EXTENSIONS={'.py','.r','.sh','.jl','.js','.mjs','.c','.cpp','.rs','.m'}

def regular(root,name):
 p=root/name
 if p.is_symlink() or not p.is_file():return None
 try:p.resolve().relative_to(root.resolve())
 except ValueError:return None
 if any(x.is_symlink() for x in [p,*p.parents]):return None
 return p

def check_completion(root,contract):
 root=Path(root);errors=[]
 for name in contract.get('required_files',[]):
  p=regular(root,name)
  if p is None or not p.stat().st_size:errors.append('missing_or_empty_required_file:'+name)
 review=regular(root,'review.md')
 if review:
  try:
   if not review.read_text(encoding='utf-8').strip():errors.append('empty_review')
  except (UnicodeError,OSError):errors.append('unreadable_review')
 candidates=sorted(p for p in root.iterdir() if p.suffix.lower() in EXTENSIONS) if root.is_dir() else []
 declaration=regular(root,'analysis_manifest.json')
 if declaration:
  try:
   name=json.loads(declaration.read_text(encoding='utf-8'))['analysis_path']
   if not isinstance(name,str) or not name or Path(name).is_absolute() or '..' in Path(name).parts:raise ValueError()
   p=regular(root,name)
   if p is None:raise ValueError()
   candidates.append(p)
  except (KeyError,TypeError,ValueError,UnicodeError,OSError):errors.append('invalid_analysis_manifest')
 valid=[]
 for candidate in candidates:
  p=regular(root,str(candidate.relative_to(root)))
  if p is None or not p.stat().st_size:continue
  try:
   source=p.read_text(encoding='utf-8')
   if not source.strip():continue
   if p.suffix.lower()=='.py':
    tree=ast.parse(source)
    if not any(isinstance(n,(ast.Call,ast.Assign,ast.AugAssign,ast.For,ast.While)) for n in ast.walk(tree)):continue
   elif not any(x.strip() and not x.lstrip().startswith(('#','//','/*','*','%')) for x in source.splitlines()):continue
   valid.append(str(p.relative_to(root)))
  except (SyntaxError,UnicodeError,OSError):continue
 if not valid:errors.append('missing_content_bearing_analysis')
 return {'passed':not errors,'errors':errors,'analysis_files':valid,'scope':'Required deliverable structure/content only; arbitrary analysis is not executed here.','isolated_regeneration_verified':False,'narrative_science_verified':False}
