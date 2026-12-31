# Komnot Haet Dia 1.301 — private submission candidate

កំណត់ហេតុឌីយ៉ា is a manuscript-inspired Khmer and Latin display/text typeface in Regular 400 and Bold 700. This folder is a candidate for review, not an accepted Google Fonts release. The design is derived and reinterpreted from OFL-licensed Noto Serif Khmer technical/outline foundations, rather than an exclusively original typeface. See provenance notes.

Install only fonts/ttf/KomnotHaetDia-Regular.ttf and Bold.ttf, after deactivating earlier versions. The copies under tests/baseline are historical V1.1 test inputs, not additional styles.

## Creator
Vandy Moung, creator and design director (Cambodian designer and creator of NadiaNotes). Noto-derived source lineage is documented in the provenance note. Required technical process disclosure is included in the submission documentation.

## Release changes
- PathOps simplification/overlap removal revised paths in 525 Regular and 588 Bold glyphs, using original-vs-cleaned unhinted glyph raster comparisons at 200 px. All revisions fell below 0.6% relative raster difference; no glyph was removed.
- Both weights retain 677 glyphs, 487 Unicode mappings, unchanged typed syllable shaping and all advances except the raw U+17BE placeholder. The V1.1 accent fixes remain. V1.3 brings default line height to 2000 units by shortening the upper portion of two coeng RO shapes; the encoded split-vowel placeholder has a positive fallback advance without changing shaped clusters.
- Correct one static weight entry per font; added the documented smart dropout control for unhinted TrueType outlines; exact OFL license description in font metadata and script metadata.
- Full outline sources are UFO. Compact TTX retains GSUB, GPOS, GDEF, naming, metrics, STAT and prep. Canonical TTFs are built using BOTH source formats.

## Build
Use Python 3.12 and fonttools 4.69.1:
    python -m pip install fonttools==4.69.1
    python tools/build.py --style Regular --output rebuilt-Regular.ttf
    python tools/build.py --style Bold --output rebuilt-Bold.ttf

## QA
Read documentation/QA-AND-RELEASE-GATES.md and tests. The offline FontBakery Google Fonts profile test is a separate test from earlier Fontspector reports and is not evidence of Google acceptance. The exact V1.301 binaries returned 0 failures, 26 warnings and 194 passes in FontBakery’s Google Fonts profile (offline). Independent proofing remains necessary.

The draft article, metadata and issue text are provided for preparation only. Before a public submission, confirm provenance and designer credits, make the verified private source repository public only with the owner’s approval, obtain native-engine and independent Khmer review of the width and vertical-metric corrections, and test the native apps. Do not include private photos or technical-reference font files.

License: SIL OFL 1.1 with original notices preserved; see OFL.txt and documentation/PROVENANCE-V1.2.md.

Source repository: https://github.com/moungvandia/komnot-haet-dia
