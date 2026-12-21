# Green Book digitization

Draft installment 14: 90/161 scans (all 28 top-level metric-tensor scans plus all five metric-tensor/buhvico scans plus all thirteen expanding-universe scans (001–006, 005 (2), 008–013), plus all four hyperspace-waves-packets scans and all ten non-local-transformer scans and the first thirty philadelphia scans). Original scans are untouched. inventory.tsv records the pinned source blob SHA and status for every scan, including pending pages. Editorial notes are in English; original Czech passages are retained where transcribed. Sketches are described rather than redrawn; ambiguous and crossed-out fragments are flagged. This is not a complete or independently reviewed edition.

## Build and verification

Run `tectonic GreenBook.tex` from this directory (or run `pdflatex GreenBook.tex` twice). The committed ninety-one-page PDF was compiled locally with pdfTeX 1.40.26 and visually inspected. Run `python checks.py` with SymPy 1.14.0 to reproduce the eighty-three checks of spherical, angular, rotating, scaled and hyperspherical metric pullbacks, radial identity, determinants, Lorentz boosts, null and rest curves, quadratic polynomials, normalized radial maps, projection matrices, an induced closed cosmological metric, a constrained generalized inverse, spiral speed, arc length, tangent phase, Gaussian packet identities periodic Gaussian Fourier coefficients, delayed characteristic factorization, LC impedance and resonance, exponential pole lattices, electromagnetic gauge invariance transformed scalar Laplacian identities, frequency-domain sign, ray charts Poynting components, static-wave cycle averages, wave curl Coulomb gradient, real energy-flux averaging cross-energy continuity, magnetic divergence and curl, monopole sphere flux and static azimuthal flux. All eighty-three passed on 2026-12-21. These are mathematical checks of the transcribed identities, not a validation of UBT or physical hypotheses. No Lean compilation was attempted.

The metric-tensor, hyperspace-waves-packets and non-local-transformer sections are complete in draft. Next: philadelphia/031 onward; reconcile uncertain lines with original scans; eventually transcribe all other folders. Do not silently correct the manuscript.



