# Green Book digitization

Draft installment 6: 40/161 scans (all 28 top-level metric-tensor scans plus all five metric-tensor/buhvico scans plus seven expanding-universe scans 001–006 and 005 (2)). Original scans are untouched. inventory.tsv records the pinned source blob SHA and status for every scan, including pending pages. Editorial notes are in English; original Czech passages are retained where transcribed. Sketches are described rather than redrawn; ambiguous and crossed-out fragments are flagged. This is not a complete or independently reviewed edition.

## Build and verification

Run `tectonic GreenBook.tex` from this directory (or run `pdflatex GreenBook.tex` twice). The committed forty-one-page PDF was compiled locally with pdfTeX 1.40.26 and visually inspected. Run `python checks.py` with SymPy 1.14.0 to reproduce the thirty-one checks of spherical, angular, rotating, scaled and hyperspherical metric pullbacks, radial identity, determinants, Lorentz boosts, null and rest curves, quadratic polynomials, normalized radial maps, projection matrices, and an induced closed cosmological metric. All thirty-one passed on 2026-12-21. These are mathematical checks of the transcribed identities, not a validation of UBT or physical hypotheses. No Lean compilation was attempted.

Next: continue metric-tensor/metricky_tensor_rozpinajici_se_vesmir/008 onward (007 is absent); reconcile uncertain lines with original scans; eventually transcribe all other folders. Do not silently correct the manuscript.



