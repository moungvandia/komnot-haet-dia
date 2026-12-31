# Quality and release gates — Version 1.300

## What was done
1. 525 Regular and 588 Bold glyphs had redundant/overlapping paths simplified with a 200-pixel raster comparison guard; maximum relative raster difference in the cleanup pass was under 0.6%. Some residual tiny path-segment warnings remain; this is not a claim of perfect outlines.
2. The tall upper stroke of exactly two coeng RO glyphs (normal/low alternate) was shortened optically. Default hhea/typo ascender 1300 and descender -700 yield the 2000-unit limit. The Windows extent envelope remains 1510/1000.
3. The U+17BE split vowel placeholder has a 1040-unit nominal advance for engines that expose the raw glyph. Modern HarfBuzz decomposition into prebase U+17C1 plus upper U+17B8 still yields all the same shaped positions and widths; all other advances unchanged. Four established Khmer reference fonts use a zero raw advance, so native-engine checking remains appropriate. Vandy confirmed the shape of ើ in his review.
4. Corrected static STAT and smart-dropout control; canonical license text and NameID 13, average advance, version/name records, script metadata; explicit designer NameID 9 Vandy Moung. The Noto copyright notices remain preserved.

## Verified tests
- FontBakery 1.1.0 Google Fonts profile, offline (--skip-network), both weights. This is a separate validator from the earlier V1.0 Fontspector results.
- All 273 existing shaping tests, 190 exact Khmer position regressions, 319 Latin Core mappings and 14 latent dotted-circle mark attachments, per weight.
- All 18,513 synthetic base/subscript/vowel clusters per weight produce exactly the same glyph names and positions as V1.1. Used mechanical combinations to stress test, not as a dictionary. All old ordinary samples fit the new default vertical bounds: Regular -652 to 1268, Bold -662 to 1276. 78 Regular and 92 Bold synthetic combinations extend below the new default box, but every tested cluster fits the Windows clipping envelope. Extremely deep synthetic combinations may need extra paragraph leading. Native Word, Font Book and Canva testing remain pending.
- All 677 glyphs per weight and 487 Unicode mappings retained. GSUB/GPOS/GDEF semantic XML unchanged from V1.1 and rebuilt source. Only intentional path cleanup and two RO optical changes affected outlines.
- Public-facing designer bio and font description credit Vandy Moung; the private provenance and formal submission draft keep the required accurate tool-use disclosure. Google's new-family checklist requires disclosure of AI use; see https://github.com/google/fonts/issues/11053.

## Remaining before submission
- The real private GitHub URL and canonical copyright record are set; original notices are retained. Verify source and contributor attribution before public release.
- Recheck quality warnings and native-platform font rendering; an independent Khmer type designer should proof the final optical changes and letter distinctions (ក/ត, ប/ច, etc.), accent forms and phrase-level readability. No claim of catalog acceptance.
- Review Noto-origin details, reference rights and OFL before publication. The historical photos and unrelated technical-reference fonts are not included.

## Final validator comparison for the exact V1.3 binaries
V1.1: 14 FAIL / 29 WARN / 177 PASS, with 222 skipped and 13 informational.
V1.3: 2 FAIL / 26 WARN / 192 PASS, with 220 skipped and 15 informational. No fatal checks or tool errors. Both remaining FAIL results are googlefonts/font_copyright (one per weight). The line height and base width checks pass. Full detailed report and historical comparison are in tests. This offline run is not a guarantee of catalog acceptance.

V1.301: 0 FAIL / 26 WARN / 194 PASS, with 220 skipped and 15 informational. No fatal checks or tool errors. Canonical copyright check now passes with the verified owner repository URL; glyphs and shaping are unchanged from V1.3.
