# Green Book digitization

Draft installment 2: 13/161 scans, metric-tensor/001,002,004–014. Original scans are untouched. inventory.tsv records the pinned source blob SHA and status for every scan, including pending pages. Editorial notes are in English; original Czech passages are retained where transcribed. Sketches are described rather than redrawn; ambiguous and crossed-out fragments are flagged. This is not a complete or independently reviewed edition.

## Build and verification

Run `tectonic GreenBook.tex` from this directory (or run `pdflatex GreenBook.tex` twice). The committed fourteen-page PDF was compiled locally with pdfTeX 1.40.26 and visually inspected. Run `python checks.py` with SymPy 1.14.0 to reproduce the seven checks of the spherical and angular metric pullbacks, radial identity, determinants and quadratic polynomial. All seven passed on 2026-12-20. These are mathematical checks of the transcribed identities, not a validation of UBT or physical hypotheses. No Lean compilation was attempted.

Next: continue metric-tensor/016 onward (015 is absent); reconcile uncertain lines with original scans; eventually transcribe all other folders. Do not silently correct the manuscript.

