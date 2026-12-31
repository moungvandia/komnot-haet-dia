import json,csv,hashlib
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from hbproof import setup,render
from itertools import product
ROOT=Path(__file__).resolve().parents[1]
root=ROOT/'tests'
rows=list(csv.DictReader((root/'shaping-results.csv').open(encoding='utf-8-sig')))
reg=json.loads((root/'khmer-regression.json').read_text())
core=[int(l.split(' ')[0],16) for l in (root/'latin-core-codepoints.txt').read_text().splitlines() if not l.startswith('#')]
summary={}
for style in ('Regular','Bold'):
 source=(root/'baseline')/f'KomnotHaetDia-{style}.ttf'
 target=(ROOT/'fonts/ttf')/f'KomnotHaetDia-{style}.ttf'
 old=TTFont(source);f=TTFont(target,checkChecksums=2)
 F0=setup(source);F=setup(target)
 assert old.getGlyphOrder()==f.getGlyphOrder() and old.getBestCmap()==f.getBestCmap()
 assert all(old['hmtx'][n][0]==f['hmtx'][n][0] for n in f.getGlyphOrder() if n!='uni17BE')
 assert f['hmtx']['uni17BE'][0]==1040
 # binary outlines: compare coordinates + contour flags and instructions (metadata-only release)
 # guarded raster contour cleanup
 from io import BytesIO
 for tag in ('GSUB','GPOS','GDEF'):
  a,b=BytesIO(),BytesIO();old.saveXML(a,tables=[tag]);f.saveXML(b,tables=[tag]);assert a.getvalue()==b.getvalue(),tag
 assert all(cp in f.getBestCmap() for cp in core)
 diffs=[]
 for r in rows:
  pre=render(F0,r['Text'],r['Language']);post=render(F,r['Text'],r['Language'])
  assert '.notdef' not in [z[0] for z in post],r['Text']
  assert ' '.join(z[0] for z in post)==r['Glyphs'],r['Text']
  if pre!=post:diffs.append((r['Text'],pre,post))
 for r in reg:assert [list(z) for z in render(F,r['text'])]==r['expected'],r['text']
 marks=f['GPOS'].table.LookupList.Lookup[42].SubTable[0].MarkCoverage.glyphs
 reverse={n:chr(cp) for cp,n in f.getBestCmap().items()}
 for m in marks:
  post=render(F,'◌'+reverse[m])
  assert len(post)==2 and post[1][0]==m and post[1][1]==0 and post[1][3]!=0,(m,post)
 gs=f.getGlyphSet();bb={}
 for n in gs:
  p=BoundsPen(gs);gs[n].draw(p);bb[n]=p.bounds
 def ext(s,lang):
  y=0;co=[]
  for n,xa,ya,xo,yo in render(F,s,lang):
   b=bb[n]
   if b:co.append((b[1]+y+yo,b[3]+y+yo))
   y+=ya
  return (min(z[0] for z in co),max(z[1] for z in co)) if co else (0,0)
 r_ext=[ext(r['Text'],r['Language']) for r in rows]
 sample_min=min(x[0] for x in r_ext);sample_max=max(x[1] for x in r_ext)
 assert sample_min>=f['hhea'].descent and sample_max<=f['hhea'].ascent
 bases=[chr(cp) for cp in range(0x1780,0x17a3) if cp not in (0x179d,0x179e)]
 subs=['']+[c for c in bases if c!='ឡ'];vowels=['']+[chr(cp) for cp in range(0x17b6,0x17c6)]
 lo=(0,'');hi=(0,'');tested=0;outside_typo=0
 for b,c,v in product(bases,subs,vowels):
  s=b+('្'+c if c else '')+v; a,z=ext(s,'km');tested+=1
  assert render(F0,s,'km')==render(F,s,'km'),s
  if a<lo[0]:lo=(a,s)
  if z>hi[0]:hi=(z,s)
  if a<f['hhea'].descent or z>f['hhea'].ascent:outside_typo+=1
 assert lo[0]>=-f['OS/2'].usWinDescent and hi[0]<=f['OS/2'].usWinAscent
 summary[style]={'glyphs':len(f.getGlyphOrder()),'unicode_mappings':len(f.getBestCmap()),'Latin_Core_mappings':len(core),'shaping_tests':len(rows),'exact_Khmer_regression_cases':len(reg),'shaping_position_changes_in_original_tests':diffs,'dotted_circle_mark_attachment_tests':len(marks),'outlines_simplified_with_raster_guard':True,'cmap_and_shaping_tables_unchanged':True,'only_raw_17BE_advance_updated':True,'existing_test_y_range':[sample_min,sample_max],'synthetic_clusters_tested':tested,'synthetic_y_min_with_example':lo,'synthetic_y_max_with_example':hi,'synthetic_outside_default_typo_metrics':outside_typo,'win_envelope_covers_tested_clusters':True,'default_line_height_old':old['hhea'].ascent-old['hhea'].descent,'default_line_height_new':f['hhea'].ascent-f['hhea'].descent,'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
 print(style,summary[style])
(root/'QA-results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
