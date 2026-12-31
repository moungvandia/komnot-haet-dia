"""One-step release build using UFO for editable outlines/advances, TTX for layout and metadata."""
from pathlib import Path
from types import SimpleNamespace
import sys
from fontTools.ttLib import TTFont, newTable
from fontTools.ufoLib import UFOReader
from fontTools.pens.ttGlyphPen import TTGlyphPointPen
ROOT=Path(__file__).resolve().parents[1]
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--style',choices=['Regular','Bold'],default='Regular')
parser.add_argument('--output',type=Path)
a=parser.parse_args(); stem='KomnotHaetDia-'+a.style
output=a.output or ROOT/'fonts/ttf'/f'{stem}.ttf'
f=TTFont(recalcTimestamp=False);f.importXML(ROOT/'sources'/f'{stem}.ttx')
# UFOs are the authoritative outline source. Compact TTX stores layout and metadata only.
if 'glyf' not in f:
 f['glyf']=newTable('glyf'); f['glyf'].glyphs={};f['glyf'].glyphOrder=f.getGlyphOrder()
if 'loca' not in f:f['loca']=newTable('loca')
with UFOReader(ROOT/'sources'/f'{stem}.ufo') as r:
 gs=r.getGlyphSet();order=f.getGlyphOrder()
 if set(gs.keys())!=set(order):raise ValueError('Glyph additions or removals must be reflected in the TTX layout source.')
 for n in order:
  obj=SimpleNamespace();pen=TTGlyphPointPen(None);gs.readGlyph(n,obj,pen)
  g=pen.glyph();g.recalcBounds(f['glyf']);f['glyf'][n]=g
  lsb=g.xMin if g.numberOfContours else obj.lib.get('org.komnothaetdia.originalLSB',0)
  f['hmtx'][n]=(round(getattr(obj,"width",0)),lsb)
 # Keep Unicode assignments in TTX authoritative, since layout glyph references may depend on them.
 # Confirm editor did not change the mapping accidentally.
 for n in order:
  obj=SimpleNamespace();gs.readGlyph(n,obj)
  cps=sorted(c for c,gn in f.getBestCmap().items() if gn==n)
  if sorted(getattr(obj,'unicodes',[]))!=cps:raise ValueError('Update Unicode mapping in TTX and UFO together: '+n)
output.parent.mkdir(parents=True,exist_ok=True);f.save(output)
print('Built',output)
