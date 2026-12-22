# Green Book digitization

Complete annotated working edition, 21 December 2026: **161/161 archival scan paths**, 160 distinct source blobs. No unrepresented scan paths remain in the edition. The original scan files are untouched.

| Source folder | Paths |
|---|---:|
| metric-tensor (top-level) | 28 |
| metric-tensor/buhvico | 5 |
| metric-tensor/metricky_tensor_rozpinajici_se_vesmir | 13 |
| hyperspace-waves-packets | 4 |
| non-local-transformer | 10 |
| philadelphia | 58 |
| scanned-calculations | 8 |
| something-insane | 31 |
| something | 4 |
| **Total** | **161** |

The earlier 114 detailed draft transcriptions are preserved. The final 47 entries consolidate the prior page-specific visual reviews: 46 condensed mathematical annotations and one exact duplicate annotation. Each entry points to its original image; inventory.tsv records the exact source SHA and edition status. The missing top-level metric-tensor numbers 003 and 015 are not archived files, and the expanding-universe folder uses 005 (2) rather than 007. The duplicate quaternion path and the doubled filename extension are intentionally preserved. This is coverage-complete, not a fully diplomatic or independently reviewed transcription. Original Czech fragments, condensed descriptions, editorial repairs and uncertain readings must not be conflated.

## Build and verification

Run `tectonic GreenBook.tex` or `pdflatex GreenBook.tex` twice from this directory. The edition includes `remaining_scans.tex` and the committed PDF has 162 pages (cover plus 161 scan entries). The PDF is a typeset edition, not a facsimile; source photographs are linked at the archived revision.

Run `python edition_checks.py` to validate the 161-path inventory, source references, duplicate and edition statuses. In a checkout containing the original scan directory, it also compares every original file's Git blob SHA. Run all mathematical checks with SymPy:

```sh
for f in *checks.py; do python "$f" || exit; done
```

All nine scripts (eight mathematical scripts and the edition audit) passed locally on 2026-12-21; the 123 checks in checks.py are supplemented by the salvage and reconstruction scripts. The source inventory was independently compared to the Git tree (161 matching paths and SHAs). No new CI, Lean proof, empirical validation, or physical novelty claim is made.

## Analytical ledgers

- [Research salvage](RESEARCH_SALVAGE.md): static Maxwell constraints and archive triage.
- [Quaternion salvage](QUATERNION_SALVAGE.md), [Lorentz reconstruction](LORENTZ_RECONSTRUCTION.md): distinguish real/complex branches, parent equations and the conditional golden-ratio identity.
- [Gradient duality](GRADIENT_DUALITY_SALVAGE.md): inverse-function correction and local Legendre transform.
- [Final scan salvage](FINAL_SCAN_SALVAGE.md): coordinate singularity, separability, radial projector, curvature, Clifford closure.
- [Single-phase metric](SINGLE_PHASE_METRIC.md) and [gauge obstruction](SINGLE_PHASE_GAUGE_OBSTRUCTION.md): limitations of particular scalar phase metric ansatzes.

These documents retain historical installment counts as dated analytical records; this README and inventory supersede their earlier backlog/status statements. The historical computational notebooks and core numerical thesis archive have now been audited; see the linked reports below. Reconcile unclear handwritten lines if a diplomatic edition is desired.

## Computational archive (follow-up)

- [Six wxMaxima notebooks](../audits/historical-wxm/README.md): exact symbolic checks and corrected numerical models.
- [1998 Mathcad and FFT/NMR archive](../audits/thesis-1998/README.md): both worksheets, three directly compiled FFT generations, corrected Bloch reference and recovered synthetic data. Original RF-on solver fails documented regression cases.

This completes the planned analytical inventory, not native execution of every historical GUI or a diplomatic transcription.
