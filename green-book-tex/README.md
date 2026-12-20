# Green Book digitization

Draft installment 1: 7/161 scans, metric-tensor/001,002,004–008. Original scans are untouched. inventory.tsv records the pinned source blob SHA and status for every scan, including pending pages. Editorial notes are in English; original Czech passages are retained where transcribed. Sketches are described rather than redrawn; ambiguous and crossed-out fragments are flagged. This is not a complete or independently reviewed edition.

## Build and verification

Run `tectonic GreenBook.tex` from this directory (Tectonic 0.17.0 used). The committed eight-page PDF was compiled locally and visually inspected. Run `python checks.py` with SymPy 1.14.0 to reproduce the three checks of the spherical metric pullback and quadratic polynomial. All three passed on 2026-12-20. These are mathematical checks of the transcribed identities, not a validation of UBT or physical hypotheses. No Lean compilation was attempted.

Next: continue metric-tensor/009 onward; reconcile uncertain lines with original scans; eventually transcribe all other folders. Do not silently correct the manuscript.
