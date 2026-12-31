from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from pathlib import Path
for sty in ('Regular','Bold'):
 p=Path('final')/f'KomnotHaetDia-{sty}.ttf'
 f=TTFont(p,recalcTimestamp=False)
 for n in ('uni17D2179A','uni17D2179A.low'):
  g=f['glyf'][n]
  assert g.numberOfContours>0
  coords=g.coordinates
  # Keep base and lower hook unchanged; shorten the ascender of the coeng RO.
  g.coordinates=GlyphCoordinates([(x,round(600+.82*(y-600))) if y>600 else (x,y) for x,y in coords])
  g.recalcBounds(f['glyf'])
 f['hhea'].ascent=f['OS/2'].sTypoAscender=1300
 f['hhea'].descent=f['OS/2'].sTypoDescender=-700
 # Provide a real fallback width for the encoded spacing vowel U+17BE.
 # HarfBuzz splits this code point before layout, so valid shaped syllables retain their prior advances.
 n=f.getBestCmap()[0x17BE]
 f['hmtx'][n]=(1040,f['hmtx'][n][1])
 widths=[w for w,lsb in f['hmtx'].metrics.values() if w>0]
 f['OS/2'].xAvgCharWidth=round(sum(widths)/len(widths))
 f['head'].fontRevision=1.3
 for n in f['name'].names:
  if n.nameID==3:n.string=f'Komnot Haet Dia {sty} 1.300'.encode(n.getEncoding())
  if n.nameID==5:n.string='Version 1.300'.encode(n.getEncoding())
  if n.nameID==9:n.string='Vandy Moung'.encode(n.getEncoding())
  if n.nameID==8:n.string='Komnot Haet Dia Project'.encode(n.getEncoding())
  if n.nameID==10:n.string=('A manuscript-inspired Khmer and Latin typeface created under the design direction of Vandy Moung; derived in part from OFL Noto Serif Khmer and adapted Latin reference components.').encode(n.getEncoding())
 f.save(Path('v13')/p.name)
