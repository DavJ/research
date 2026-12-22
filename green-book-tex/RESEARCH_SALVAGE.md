# Research salvage ledger — 2026-12-21

This is an analytical triage separate from the 115-page LaTeX edition: no inventory status has changed and no new PDF is claimed. Six previously pending scans visually inspected. Original source identities:
- green-book/philadelphia/055-vytrzeno.jpeg — 6dee742831b244d3238bab5cfddebd573df1eb20
- green-book/philadelphia/056-vytrzeno.jpeg — 5e9650fb4ff1f88a116173d543e077dae8b7cae7
- green-book/philadelphia/057-vytrzeno.jpeg — 80777c116c5776edf14126262cef6773e57f2ece
- green-book/philadelphia/058-vytrzeno.jpeg — 196f5b137805c5c519deb2d35ad79317e2cbd46c
- green-book/scanned-calculations/how_to_get_imaginary_quaternion_by_multiplication_of_2_quaternions.jpg — f401ba790e27b989d7d5ef5c92c2206a321e1452
- green-book/something-insane/001.jpeg — b5023addbd16d3fa225158e7192304602b0c2bfb

## Philadelphia 055–058 — reviewed / conditional salvage

- 055 (“Logický důkaz”): notes nonunique vector potential for the same B and invokes LKP (apparently Lorenz gauge condition) to use curl curl A = -Delta A in static case. Valid when grad div A=0, e.g. Coulomb gauge; static Lorenz gauge reduces to it if scalar potential time-independent. Gauge condition alone does not ensure a solution for an arbitrary B. Global boundary and topology constraints remain.
- 056 (“určení rotace”): B=(bx*x,by*y,bz*z)/r^3. The displayed Laplacian sign is consistent with -curl B, but boxed J appears to retain the same sign despite J=-Delta A/mu0; correction J=curl B/mu0 = 3*((by-bz)yz,(bz-bx)xz,(bx-by)xy)/(mu0*r^5).
- 057: notices equal coefficients give J=0 and asks how static B is produced without current; suggests quasi-spherical anisotropic field bz=0,bx=by. For nonzero equal coefficients magnetic flux is 4*pi*b and requires a monopole singularity; for unequal coefficients div B generally nonzero outside origin. Proposed anisotropic field is not itself Maxwell-admissible.
- 058: incomplete conclusion suggests combined electrostatic and magnetostatic fields; no mechanism established.

Editorial extension (not historical claim): let D=diag(bx,by,bz), T=tr D, Q=rvec^T D rvec. On r>0 set psi=(Q-T*r^2/3)/(2*r^3). Then B_T=B-grad psi has zero divergence and same curl; subtract T*rvec/(3*r^3) to also remove monopole flux. Result B_0=3*(Q-T*r^2/3)*rvec/(2*r^5). Angular average of Q/r^2 is T/3, hence flux zero. Nonzero anisotropic B_0 has divergent magnetic energy near origin (radial integral proportional to integral dr/r^2). A regularized field with boundary/source specifications would be a separate inverse-design problem. Candidate benchmark for UBT constraint checking, not light bending or novel physics. VERIFIED local algebra; global finite-energy physical realization OPEN. Rejected: generic original B as Maxwell magnetic field.

## Quaternion scan — reviewed

how_to_get_imaginary_quaternion_by_multiplication_of_2_quaternions.jpg lists orthogonal imaginary factors, scalar factor, general compensated scalar product. For real Hamilton quaternions q=(a,v), r=(b,w), scalar(qr)=ab-v.w. Complete nonzero factorization of any pure imaginary target P: choose any nonzero q, r=conj(q)*P/N(q), N(q)=a^2+v.v. If P unit and q unit, r unit. This bypasses case splitting. For biquaternions the algebraic norm is bilinear, not a positive Hermitian norm. Invertibility requires N(q)!=0; e.g. 1+i_complex*i_quaternion has N=0. Thus do not extend real norm claims to all complex quaternions. Standard algebra, potential test oracle for UBT, no FTL implication.

## Something-insane 001 — reviewed

Static 1D A''=-mu J, attempts to eliminate RHS by reparametrizing x. Where A'!=0, choose u=A(x), then ordinary second derivative d²A/du²=0, but metric g_uu=(dx/du)^2 must be transformed. Example A=x², x>0: u=x², g=1/(4u), Laplace-Beltrami A remains 2, whereas ordinary second derivative vanishes. Coordinate removal of source REJECTED. Reuse covariant operator as a regression test; determine whether later pages add anything beyond existing flat pullback audits.

## Verification

Run python salvage_checks.py (executed locally 2026-12-21, 7 assertion groups passed). Scope: local symbolic identities, quaternion inverse, and scalar coordinate counterexample. No Lean compilation or physical experiment. Scan review does not equal full transcript.

## Repository-wide next stage (tree inspected on research/green-book-transcription)

Six wxMaxima documents:
- ionospheric-transfer/ionospheric-transfer.wxm — passive transfer function, pole and loss checks; compare LC research.
- A-field-cavity/num-sol.wxm — verify boundary problem and gauge-invariant observable; scalar G audit prerequisite.
- FTL-problem/pauli12.wxm — quaternion/matrix map and preserved quadratic form; check reality.
- FTL-problem/new_dev.wxm — solve residual equations, check omitted factors and branches.
- FTL-problem/conversion_table_lorentz_to_biquats.wxm — reproduce transformation and determinant/signature.
- FTL-problem/lorentz_transform.wxm — standard comparator baseline.
No standalone .m or .oct scripts found in this tracked tree (not a claim about other branches or ZIP contents). Also identified two .MCD Mathcad files and historical FFT/NMR C++ sources under thesis-1998; separate computational archive candidate.
Maxima and Octave executables not found on PATH. Do not mark notebooks reproduced until audited; portable Python/SymPy or numerical translations are alternative checks, not native execution.

Critical path: 34 scan paths not yet inspected in this triage, then complete transcript/edition and audit six notebooks. Do not prioritize unsupported exotic device claims. No new CI, no merge.

## Quaternion follow-up — 2026-12-21

Six distinct images visually reviewed plus one exact duplicate (7 formerly pending paths). See [QUATERNION_SALVAGE.md](QUATERNION_SALVAGE.md) and [quaternion_salvage_checks.py](quaternion_salvage_checks.py). Complete case classification of two reconstructed sign conventions; exact LC polynomial connection only under unit product normalization. Original complex-prefactor correction excludes orthogonal pure/pure branch; scalar/pure branch still yields phi at unit product. Local SymPy run PASS. No physical interpretation, no Lean/CI, no PDF update. Analytical coverage 127/161 scan paths (114 formal edition, 13 additional triaged including duplicate). Next: remaining 34 scan paths, then audit historical computational notebooks.

## Gradient-coordinate follow-up — 2026-12-21

Twelve additional images visually reviewed: something-insane/002–013. See [GRADIENT_DUALITY_SALVAGE.md](GRADIENT_DUALITY_SALVAGE.md) for pinned sources, corrected 1D reduction, invalid elementwise inverse Jacobian, and local 2D Legendre duality: Delta L = S(grad L)*det Hess L for invertible Hessian. Harmonicity preserved locally in 2D; general sources are not removed. Six local SymPy assertion groups passed (reproducer included). No new physical claim, Lean/CI or PDF change. Analytical coverage 139/161 paths (114 formal draft + 25 additional triaged including duplicate), 22 remain: something-insane/014–031 and something/001–004.

## Final scan triage — 2026-12-21

All final 22 scan paths visually reviewed: something-insane/014–031 (028.jpeg.jpeg) and something/001–004. See [FINAL_SCAN_SALVAGE.md](FINAL_SCAN_SALVAGE.md) and [final_scan_checks.py](final_scan_checks.py). Pinned sources, page-level analysis and editorial derivations: singular symmetric separable chart, rank-one factorization criterion, radial projector vs full line element, flatness obstruction, local metric cosine, explicit even Lorentz Clifford/biquaternion isomorphism. Local SymPy and blade checks PASS. Analytical coverage 161/161 (114 formal draft + 47 additional triaged including duplicate); 0 pending scan paths. No full transcription, PDF rebuild, Lean, CI or merge claimed. Next: consolidate formal edition and audit six wxMaxima documents, then Mathcad/FFT archive as appropriate.
