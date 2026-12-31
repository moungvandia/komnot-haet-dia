from fontTools.ttLib import TTFont,newTable
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.otlLib.builder import buildStatTable
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
root=ROOT/'reconstructed/work';out=ROOT/'reconstructed/final';out.mkdir(parents=True,exist_ok=True)
for sty in ['Regular','Bold']:
 p=root/f'KomnotHaetDia-{sty}.ttf';f=TTFont(p,recalcTimestamp=False)
 value=dict(value=400,name='Regular',flags=2,linkedValue=700) if sty=='Regular' else dict(value=700,name='Bold')
 buildStatTable(f,[dict(tag='wght',name='Weight',ordering=0,values=[value])],elidedFallbackName='Regular')
 # Standard TrueType smart dropout instructions for unhinted outlines.
 prep=newTable('prep');prep.program=Program();prep.program.fromBytecode(bytes.fromhex('B801FF85B0048D'));f['prep']=prep
 # Make the maxp interpreter storage adequate for two pushed operands.
 f['maxp'].maxStackElements=max(f['maxp'].maxStackElements,1)
 for rec in f['name'].names:
  if rec.nameID==13:rec.string='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'.encode(rec.getEncoding())
 f.save(out/p.name)
shutil.copy(ROOT/'OFL.txt',out/'OFL.txt')
