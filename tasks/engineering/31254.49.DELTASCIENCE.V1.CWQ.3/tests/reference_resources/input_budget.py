"""Public512MiB engineering precheck, not a scientific threshold."""
import ast,math,struct,zipfile
from pathlib import Path
import numpy as np
LIMIT=512*1024*1024
def check_npz_budget(path,root):
 p=Path(path)
 if not p.exists():return
 if not p.resolve().is_relative_to(Path(root).resolve()):raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: native path escapes outputs')
 if p.stat().st_size>LIMIT:raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: native input allocation budget')
 try:
  with zipfile.ZipFile(p) as z:
   if sum(m.file_size for m in z.infolist())>LIMIT:raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: archive allocation budget')
   for name in z.namelist():
    if not name.endswith('.npy'):continue
    with z.open(name) as f:
     try:
      version=np.lib.format.read_magic(f);size=2 if version==(1,0) else 4;b=f.read(size)
      if len(b)!=size:continue
      if struct.unpack('<H' if size==2 else '<I',b)[0]>10000:raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: header allocation budget')
     except (ValueError,EOFError,struct.error):continue
    with z.open(name) as f:
     try:
      version=np.lib.format.read_magic(f)
      if version==(1,0):shape,order,dtype=np.lib.format.read_array_header_1_0(f,max_header_size=10000)
      elif version==(2,0):shape,order,dtype=np.lib.format.read_array_header_2_0(f,max_header_size=10000)
      elif version==(3,0):
       length=struct.unpack('<I',f.read(4))[0];header=ast.literal_eval(f.read(length).decode('utf-8'));shape=header['shape'];dtype=np.dtype(header['descr'])
      else:continue
      if math.prod(shape)*dtype.itemsize>LIMIT:raise RuntimeError('VERIFIER_INFRASTRUCTURE_FAILURE: declared array allocation budget')
     except (ValueError,EOFError,TypeError,OverflowError,SyntaxError,KeyError,RecursionError):continue
 except (zipfile.BadZipFile,OSError):return
