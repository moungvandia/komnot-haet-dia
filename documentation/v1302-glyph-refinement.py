from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from pathlib import Path
root=Path(__file__).resolve().parent
def smooth(t): 
 t=max(0,min(1,t)); return t*t*(3-2*t)
for sty in ['Regular','Bold']:
 f=TTFont(root/'before'/f'KomnotHaetDia-{sty}.ttf',recalcTimestamp=False)
 for n in ['uni1782','uni178217B6','uni178217C5']:
  g=f['glyf'][n];coords=g.coordinates; ends=g.endPtsOfContours
  out=[];start=0
  for i,end in enumerate(ends):
   pts=list(coords[start:end+1]);start=end+1
   xs,ys=zip(*pts);xmin,xmax=min(xs),max(xs);ymin,ymax=min(ys),max(ys)
   cx=(xmin+xmax)/2;cy=(ymin+ymax)/2
   is_counter=(xmax-xmin<190 and ymax-ymin<220 and xmin>290 and ymin>100 and ymax<400 and xmax-xmin>25)
   # The counter opens noticeably; the ligature counter was much smaller than the standalone letter's.
   for x,y in pts:
    if is_counter:
     factor=(1.18 if sty=='Regular' else 1.21) if n=='uni1782' else (1.62 if sty=='Regular' else 1.55)
     newx=cx+(x-cx)*factor;newy=cy+(y-cy)*factor
    else:
     # Thin the body across the left, bottom and shoulder without disrupting the vowel join.
     # The transition fades toward the existing vowel attachment at x>=650.
     w=1-smooth((x-520)/140) if n!='uni1782' else 1
     centerx=400;centery=340
     frac=(.065 if sty=='Regular' else .07) if n=='uni1782' else (.085 if sty=='Regular' else .065)
     newx=x+(centerx-x)*frac*w
     newy=y+(centery-y)*frac*w
    # Give the right-side vowel a little more space, retaining the existing joined shoulder.
    if n!='uni1782':
     newx += 18*smooth((x-590)/170)
    out.append((round(newx),round(newy)))
  g.coordinates=GlyphCoordinates(out);g.recalcBounds(f['glyf']);f['hmtx'][n]=(f['hmtx'][n][0]+(18 if n!='uni1782' else 0),g.xMin)
 widths=[w for w,lsb in f['hmtx'].metrics.values() if w>0]
 f['OS/2'].xAvgCharWidth=round(sum(widths)/len(widths))
 f['head'].fontRevision=1.302
 for name in f['name'].names:
  if name.nameID==3:name.string=f'Komnot Haet Dia {sty} 1.302'.encode(name.getEncoding())
  if name.nameID==5:name.string='Version 1.302'.encode(name.getEncoding())
 f.save(root/'candidate'/f'KomnotHaetDia-{sty}.ttf')
