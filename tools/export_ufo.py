"""Export the release font to editable UFO 3 and full TTX (layout + outlines)."""
from pathlib import Path
from types import SimpleNamespace
import sys
from fontTools.ttLib import TTFont
from fontTools.ufoLib import UFOWriter
ROOT=Path(__file__).resolve().parents[1]
path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'fonts/ttf/KomnotHaetDia-Regular.ttf'
f=TTFont(path);gset=f.getGlyphSet();cm=f.getBestCmap();reverse={}
for cp,n in cm.items():reverse.setdefault(n,[]).append(cp)
style=f['name'].getDebugName(2)
stem='KomnotHaetDia-'+style
ufo=ROOT/'sources'/f'{stem}.ufo'; src=ROOT/'sources'/f'{stem}.ttx'
f.saveXML(src)
with UFOWriter(ufo,formatVersion=3) as w:
 info=SimpleNamespace(familyName='Komnot Haet Dia',styleName=style,versionMajor=1,versionMinor=300,unitsPerEm=f['head'].unitsPerEm,
  ascender=f['hhea'].ascent,descender=f['hhea'].descent,capHeight=f['OS/2'].sCapHeight,xHeight=f['OS/2'].sxHeight,
  copyright=f['name'].getDebugName(0),openTypeNameLicense=f['name'].getDebugName(13),openTypeNameLicenseURL=f['name'].getDebugName(14),
  openTypeOS2WinAscent=f['OS/2'].usWinAscent,openTypeOS2WinDescent=f['OS/2'].usWinDescent,
  openTypeOS2TypoAscender=f['OS/2'].sTypoAscender,openTypeOS2TypoDescender=f['OS/2'].sTypoDescender,openTypeOS2TypoLineGap=0,
  openTypeHheaAscender=f['hhea'].ascent,openTypeHheaDescender=f['hhea'].descent,openTypeHheaLineGap=0,
  openTypeOS2WeightClass=f['OS/2'].usWeightClass,openTypeOS2WidthClass=5,postscriptFontName=stem)
 w.writeInfo(info);w.writeLib({'public.glyphOrder':f.getGlyphOrder(),'org.komnothaetdia.layoutSource':'../'+stem+'.ttx'})
 gs=w.getGlyphSet()
 for n in f.getGlyphOrder():
  a,lsb=f['hmtx'][n];obj=SimpleNamespace(width=a,unicodes=reverse.get(n,[]),lib={'org.komnothaetdia.originalLSB':lsb})
  gs.writeGlyph(n,obj,gset[n].drawPoints)
 gs.writeContents();w.writeLayerContents()
print('Exported',len(f.getGlyphOrder()),'glyphs',ufo)
