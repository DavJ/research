# Final scan triage: metrics, separability and Clifford closure

2026-12-21. Editorial analysis of the last 22 pending scan paths. This is not a literal transcription; right-edge clipping and ambiguous handwriting occur in places. Original claims and modern corrections are distinguished. The formal 115-page edition is unchanged.

## Pinned sources
- green-book/something-insane/014.jpeg — de4dcaa7e2f57fb9f3de996a79a6a38069c4d704
- green-book/something-insane/015.jpeg — 458f32e6861992a5a4a9b8d7d38bf5bd9eec9150
- green-book/something-insane/016.jpeg — 2a5a7ac1f7d9313c2a06242f4f11530dc1c98531
- green-book/something-insane/017.jpeg — f125b711cd1df4cb6969a11602d45be8f7a3466a
- green-book/something-insane/018.jpeg — c297539b0d67313c6e851ab9d5ded45db97a8eb9
- green-book/something-insane/019.jpeg — 9c6837497e2cc1375a1a3dd72fd4a492e2e03993
- green-book/something-insane/020.jpeg — 0a0c8d0143802e3301f2c21125aaa91f046a291b
- green-book/something-insane/021.jpeg — f6ce3621eb6365cfbdce0afee6e8af0275d62022
- green-book/something-insane/022.jpeg — de4389a3ebb30e7848aa98e997d2aadc240f2cb7
- green-book/something-insane/023.jpeg — c10bd844d755f014bc8041c34ce66410a4042777
- green-book/something-insane/024.jpeg — 78e3fce41c996f8eb85933b28493d9d6515a550a
- green-book/something-insane/025.jpeg — 776fcb1984bc99dc126f32364e13746ae0f0f6ab
- green-book/something-insane/026.jpeg — d78bbf6f49c7e25506472d577850cb673710bdf6
- green-book/something-insane/027.jpeg — 997093973195239098bdf7cf394aecae67cefdd8
- green-book/something-insane/028.jpeg.jpeg — e71cfda6b702c7dd34583387745a8494712639ac
- green-book/something-insane/029.jpeg — 0999d0c8b868b33769295d6938b2b34b3f082819
- green-book/something-insane/030.jpeg — c5eead777bd5e551020df1bffd7c40a8710ce5fb
- green-book/something-insane/031.jpeg — 656592dd3b4324592df62f350b5e3bebd3b020d4
- green-book/something/001.jpeg — 602df7f40d8b5884b1935ed1ed07dc113a7f4b05
- green-book/something/002.jpeg — 13a14b35dc5aefc9bb972dee2d687fb1724b6eae
- green-book/something/003.jpeg — 9c7f57cd56b6dd23a3b661fd7ba8d7764c61f060
- green-book/something/004.jpeg — d0f2cf3b017497e01a081c9ea08cab7a9626a07a

## Page-level inventory
| Scan | Historical topic | Evaluation |
|---|---|---|
| insane 014 | Treat y as fixed parameter, solve coupled ODEs, use constants A,B and boundary conditions | Partial ODE reduction only; arbitrary data must also satisfy transverse PDE and compatibility. |
| 015 | Odd coordinate functions, comparison to GR, source-free waveguide/resonator | Correct distinction J=0 does not imply zero field; no removal of a nonzero source by coordinates. |
| 016 | Covariant vector potential transformation; product ansatz with swapped arguments | Correct covector transformation in first lines; subsequent reciprocal-component approach invalid. |
| 017 | Both transformed components set to zero; diagonal x=y conditions | A nonzero covector cannot be made zero by invertible Jacobian. Diagonal tests alone insufficient. |
| 018 | Equal logarithmic inverse derivatives X/X'=Y/Y'; starts line-element expansion | On interval where ratios defined this implies X proportional to Y and singular coordinate ansatz. |
| 019 | Expands dx²+dy² into new-coordinate metric | Standard pullback by inverse-map Jacobian; valid when invertible. |
| 020 | Factors quadratic form as two squares | Correct Euclidean Gram form; determinant square. |
| 021 | Taylor expansions, product separation and mixed terms | Mixed term valid for products; second pure derivatives need factor 1/2. |
| 022 | Cartesian metric conditions; revisits Taylor product | Orthogonality/normalization at a point not equivalent to vanishing curvature on a neighborhood. Metric symmetric; antisymmetric part invisible in ds². |
| 023 | Coefficients a_i b_j=c_ij, excess equations, acknowledges not every function separates | Rank-one factorization criterion; correct scaling redundancy and compatibility count below. |
| 024 | Spherical versus projected grids, seeks coordinates with Euclidean line element | Sphere cannot be isometrically flattened on open region; distinguish projections from intrinsic metric. |
| 025 | Chain rule for path length, complex norm | Length along a path is not a single endpoint scalar differential in general. Complex conjugate product gives Euclidean squared norm for real components. |
| 026 | Differentiates s²=alpha²+beta², observes (ds)² differs from full line element | Radial-projection insight correct; rank-one metric. |
| 027 | Attempts multiplicative separation of Euclidean norm and Taylor at origin | Norm not differentiable at origin; nonseparable even away in open quadrants. |
| 028.jpeg.jpeg | Local orthogonality and cosine cross term; metric encodes angles | Correct for Euclidean/Riemannian inner product, with scale factors. Not a finite-distance curved-space cosine rule. |
| 029 | Tries constructing metric from two scalar distance derivatives | Missing mixed-term factor 2; outer product rank at most one; cannot be 2D nondegenerate metric. |
| 030 | Expands two transformed coordinate differentials | Correct Gram pullback in readable final terms. |
| 031 | Concludes three equations for two coordinate functions | Correct equations for a flat target. Integrability/nonzero determinant needed; curvature obstruction below. |
| something 001 | Grade count in 2D/3D and binomial expansion | Correct 2^n count. |
| 002 | 4D multivector grades and multiplication | Grade count 1+4+6+4+1=16 correct; uses wedge notation for geometric product including scalar, must distinguish. |
| 003 | Fourth direction cannot emerge by multiplying only 3D vectors; binomial symmetry | Correct for fixed orthogonal nested Clifford subalgebra; not an emergent spacetime result. |
| 004 | Binomial coefficients and 2 choose correction | 2*choose(n,2)+n=n² valid; full sum follows binomial theorem, not partial doubling for even n. |

## A. Coordinate singularity and genuine field curvature
For x'=X(x)Y(y), y'=X(y)Y(x), J=d(x',y')/d(x,y). The covector column A transforms as A'=J^{-T}A. Therefore A'=0 iff A=0 for det J nonzero. The field F=dA transforms tensorially; a gauge A -> A+dchi does not change F. A can be gauged to zero on a contractible patch iff F=0 there. These are separate operations.

On the diagonal x=y, det J=(X'Y)^2-(XY')^2. The ratio equality written on 018, X/X'=Y/Y', wherever defined and nonzero, implies (log|X/Y|)'=0, hence Y=cX on each connected interval. Then x'=y'=cX(x)X(y), det J=0 throughout that product patch. The proposed chart collapses one dimension. Even before imposing this equality, a nonsingular J cannot annihilate nonzero A.

## B. Separability and a Theta Grid diagnostic
For nonzero smooth f on a connected rectangular patch, f=X(x)Y(y) iff (log|f|)_xy=0, equivalently f*f_xy-f_x*f_y=0. Sufficiency follows by integrating the mixed log derivative, then exponentiating with the constant sign. For sampled values or Taylor coefficient matrix C, rank(C)<=1 iff every 2x2 minor vanishes. For nonzero m-by-n rank-one C, there are m+n-1 independent parameters (one scale redundancy), so codimension (m-1)(n-1), rather than mn-(m+n). A sum of r separated terms gives rank <=r, and an SVD yields the best rank-r Frobenius approximation for real/complex finite samples. For Theta Grid this is a proposed baseline comparison on held-out data, not a result about its accuracy. A separable theta kernel does not guarantee separability of arbitrary target data.

For f=sqrt(x²+y²), f*f_xy-f_x*f_y=-2xy/(x²+y²), so it does not separate on open quadrants. At (0,0) no ordinary differentiability.

## C. Distance, cosine and curvature
For r=sqrt(x²+y²), (dr)^2=(x dx+y dy)^2/r². The corresponding matrix P=grad(r) grad(r)^T has rank 1 and null tangent (-y,x). The missing tangential contribution is exactly (x dy-y dx)^2/r². Therefore dx²+dy²=dr²+r² dtheta², not dr² alone. More generally a real scalar phase phi supplies a rank <=1 form dphi tensor dphi; a sum of m real scalar differential outer products has rank <=m. This limits a specific metric ansatz, not all phase-based UBT constructions (complex/algebra-valued phases, Hessians, independent coframes or other structures need separate analysis).

For a smooth map into the Euclidean plane with square Jacobian J, g=J^T J and det g=(det J)^2. If J is invertible, g is locally flat because it is a coordinate pullback of a flat metric. The three equations on page 031 are thus locally solvable for a positive definite 2D metric precisely if Gaussian curvature vanishes on a sufficiently small neighborhood. Example ds²=da²+h(a)^2 db², h>0: K=-h''/h. For h=a, K=0; for h=R sin(a/R), K=+1/R²; for h=R sinh(a/R), K=-1/R². A sphere or hyperbolic plane cannot be obtained by a same-dimensional coordinate change of a Euclidean plane. Immersions into a higher-dimensional ambient space are distinct.

The modern interpretation of 028 is cos(gamma)=g12/sqrt(g11*g22) for independent coordinate tangent vectors in a positive definite metric. This is a local tangent-space relation, not the spherical/hyperbolic finite-triangle cosine law.

## D. Clifford algebra closure
The final four scans use the grade dimensions choose(n,k). The exterior product wedge and Clifford geometric product are distinct: for vectors uv=u dot v+u wedge v. Thus a wedge square is zero, but a geometric square is the signed norm squared. In real Cl(1,3) take orthogonal generators e0²=+1, ei²=-1. Set sigma_i=ei e0 for i=1,2,3. They are even, square to +1, anticommute, and generate all 8 even basis blades. I=sigma1 sigma2 sigma3 is central in this even algebra with I²=-1. Set q_i=-I sigma_i. Then q_i²=-1, q1 q2=q3 cyclically, and I commutes with q_i. This gives a real-algebra isomorphism Cl^+(1,3) ~= Cl(3,0) ~= complexified H, not an identification with the full 16-dimensional real Cl(1,3). Products of elements of the subalgebra on a fixed set of orthogonal generators cannot introduce a missing generator; the span of basis masks with that bit absent is closed under multiplication. No claim that a fourth dimension dynamically emerges from three.

This explicit algebraic bridge is a useful candidate for UBT conventions/tests. It does not derive dynamics, physical metric, gauge group or FTL. The historical scans did not supply this explicit map; it is editorial reconstruction.

## Reproduction
Run python final_scan_checks.py with SymPy. Local run PASS: Jacobian, separability, radial projector, curvature, Clifford algebra and grade counts. Symbolic checks plus finite blade computation, not Lean proof. No CI, no physical experiments, no PDF rebuild.

Final analytical inventory: 161/161 tracked scan paths covered (114 in formal draft, 47 additionally triaged including one exact duplicate), 0 pending analytical scan paths. This is not complete LaTeX transcription. Next: consolidate remaining 47 into edition and audit historical six wxMaxima documents, then Mathcad/FFT archive as appropriate.
