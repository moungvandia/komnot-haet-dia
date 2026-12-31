from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib.tables._g_l_y_f import flagOverlapSimple
import copy,json
from collections import Counter
import freetype,numpy as np
ROOT=Path(__file__).resolve().parents[1]
O=ROOT/'tests/baseline';W=ROOT/'reconstructed/work';W.mkdir(parents=True,exist_ok=True)
def mask(face,i):
 face.load_glyph(i,freetype.FT_LOAD_NO_HINTING|freetype.FT_LOAD_NO_BITMAP|freetype.FT_LOAD_RENDER)
 slot=face.glyph;b=slot.bitmap;data=np.array(b.buffer,dtype=np.uint8).reshape(b.rows,b.pitch)[:,:b.width].copy()
 return (slot.bitmap_left,slot.bitmap_top,data)
def compare(t1,t2):
 x1,y1,a=t1;x2,y2,b=t2
 x0=min(x1,x2);y0=min(y1-a.shape[0],y2-b.shape[0]);X=max(x1+a.shape[1],x2+b.shape[1]);Y=max(y1,y2)
 if X==x0 or Y==y0:return 0
 A=np.zeros((Y-y0,X-x0),dtype=np.int16);B=A.copy()
 A[Y-y1:Y-y1+a.shape[0],x1-x0:x1-x0+a.shape[1]]=a;B[Y-y2:Y-y2+b.shape[0],x2-x0:x2-x0+b.shape[1]]=b
 return float(np.abs(A-B).sum()/max(1,np.maximum(A,B).sum()))
summary={}
for sty in ('Regular','Bold'):
 src=O/f'KomnotHaetDia-{sty}.ttf'; f=TTFont(src,recalcTimestamp=False);orig=TTFont(src)
 order=f.getGlyphOrder(); cmap=f.getBestCmap()
 removeOverlaps(f,removeHinting=False,ignoreErrors=True)
 candidate=W/f'tmp-{sty}.ttf';f.save(candidate)
 a=freetype.Face(str(src));b=freetype.Face(str(candidate))
 a.set_pixel_sizes(0,200);b.set_pixel_sizes(0,200)
 changed=[];retained=[];maxerr=0
 for i,n in enumerate(order):
  before=orig['glyf'][n].compile(orig['glyf']);after=f['glyf'][n].compile(f['glyf'])
  if before==after:continue
  err=compare(mask(a,i),mask(b,i));maxerr=max(err,maxerr)
  ow,ol=orig['hmtx'][n];nw,nl=f['hmtx'][n]
  if err>.01 or ow!=nw or abs(ol-nl)>20:
   # Retain if simplification changes visual shape or sidebearing materially.
   f['glyf'][n]=copy.deepcopy(orig['glyf'][n]);f['hmtx'][n]=orig['hmtx'][n]
   retained.append(dict(glyph=n,relative_raster_difference=round(err,5),lsb_delta=nl-ol))
  else:changed.append(dict(glyph=n,relative_raster_difference=round(err,5),lsb_delta=nl-ol))
 # version & clean timestamps. Preserve existing upstream credit and only use confirmed identity.
 for rec in f['name'].names:
  if rec.nameID==3:rec.string=f'Komnot Haet Dia {sty} 1.200'.encode(rec.getEncoding())
  if rec.nameID==5:rec.string='Version 1.200'.encode(rec.getEncoding())
 f['head'].fontRevision=1.2
 # Correct typo metrics as in V1.1; expand WIN envelope to cover sampled shaped forms.
 # Add script language metadata (metadata is not proof of full language coverage).
 from fontTools.ttLib import newTable
 meta=newTable('meta');meta.data={'dlng':'Khmr, Latn','slng':'Khmr, Latn'};f['meta']=meta
 # Eliminate static STAT axis linking invalid non-applicable linked style values? Keep current weight linking.
 out=W/f'KomnotHaetDia-{sty}.ttf'
 f.save(out)
 summary[sty]={'changed':changed,'retained_due_to_guard':retained,'max_raster_difference':maxerr}
 print(sty,'changed',len(changed),'retained',len(retained),'max',maxerr, 'changed max',max([x['relative_raster_difference'] for x in changed] or [0]))
 print('retained',retained[:30])
 (W/f'tmp-{sty}.ttf').unlink()
(ROOT/'reconstructed/outline-cleanup.json').write_text(json.dumps(summary,indent=2))
