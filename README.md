# Komnot Haet Dia 1.308 — public submission candidate

កំណត់ហេតុឌីយ៉ា is a Khmer and Latin display/text typeface inspired by Khmer typewriter-era book typography from the 1980s (អង្គុលីលេខ) in Regular 400 and Bold 700. This folder is a candidate for review, not an accepted Google Fonts release. The design is derived and reinterpreted from OFL-licensed Noto Serif Khmer technical/outline foundations, rather than an exclusively original typeface. See provenance notes.

![Komnot Haet Dia Regular and Bold specimen](documentation/KomnotHaetDia-V1.308-Specimen.png)

Install only fonts/ttf/KomnotHaetDia-Regular.ttf and Bold.ttf, after deactivating earlier versions. The copies under tests/baseline are historical V1.1 test inputs, not additional styles.

## Creator
Vandy Moung, creator and design director (Cambodian designer and creator of NadiaNotes). Noto-derived source lineage is documented in the provenance note.

## Release changes
- **1.308:** Restored the opening hook of ហ in the base and vowel-associated forms, and slightly enlarged the bodies of គ and ត toward the common baseline for more balanced optical size. [Ha proof](documentation/KomnotHaetDia-1.307-Ha-Proof.png) and [optical size proof](documentation/KomnotHaetDia-1.308-Optical-Size-Proof.png). All advances, character mappings and shaping tables are unchanged from 1.306.
- **1.306:** Refined the head and optical size of គ, redrew the គា vowel connection to follow the flowing shape of កា, and repositioned coeng ន in គ្នា, គ្នោ and គ្នៅ. Both weights retain their existing advances and all unrelated glyphs. [Before/after proof](documentation/KomnotHaetDia-1.306-Ka-Ko-Proof.png).
- **1.302:** Refined គ and the right-vowel ligatures គា and គៅ in Regular and Bold, with lighter body contours, more open counters and a slightly wider right-vowel connection. All other glyph outlines and the shaping tables are unchanged. [Before/after glyph proof](documentation/KomnotHaetDia-1.302-Glyph-Proof.png).
- PathOps simplification/overlap removal revised paths in 525 Regular and 588 Bold glyphs, using original-vs-cleaned unhinted glyph raster comparisons at 200 px. All revisions fell below 0.6% relative raster difference; no glyph was removed.
- Both weights retain 677 glyphs, 487 Unicode mappings, unchanged glyph substitution; earlier changes include the raw U+17BE placeholder advance, and 1.302 adds 18 units to two right-vowel ligatures. The V1.1 accent fixes remain. V1.3 brings default line height to 2000 units by shortening the upper portion of two coeng RO shapes; the encoded split-vowel placeholder has a positive fallback advance without changing shaped clusters.
- Correct one static weight entry per font; added the documented smart dropout control for unhinted TrueType outlines; exact OFL license description in font metadata and script metadata.
- Full outline sources are UFO. Compact TTX retains GSUB, GPOS, GDEF, naming, metrics, STAT and prep. Canonical TTFs are built using BOTH source formats.

## Build
Use Python 3.12 and install the pinned dependencies:

```sh
python -m pip install -r requirements.txt
bash sources/build.sh
```

To rebuild both weights without overwriting the checked-in TTFs, pass an output directory: `bash sources/build.sh /tmp/komnot-rebuild`. Both rebuilt V1.308 files were verified byte-for-byte against the checked-in binaries.

## QA
Read documentation/QA-AND-RELEASE-GATES.md and tests. The offline FontBakery Google Fonts profile test is a separate test from earlier Fontspector reports and is not evidence of Google acceptance. The exact V1.301 binaries returned 0 failures, 26 warnings and 194 passes in FontBakery’s Google Fonts profile (offline). Both V1.301 weights were tested on macOS and Windows by Vandy Moung, who reported successful installation and typing in Khmer and English. V1.308 was validated with FontBakery (0 failures, 26 warnings), 18,786 shaping cases per weight, and byte-identical rebuilds; fresh native application testing remains pending. Independent proofing remains necessary.

The source repository is public as of 31 December 2026. Word, Canva and independent Khmer type-design review remain to be checked. The original online reference images and unrelated font files are not distributed.

License: SIL OFL 1.1 with original notices preserved; see OFL.txt and documentation/PROVENANCE-V1.2.md.

Source repository: https://github.com/moungvandia/komnot-haet-dia



