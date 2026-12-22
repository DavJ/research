# Quaternion salvage — 2026-12-21

This is editorial analysis, not a literal transcription or claim of historical priority.
Seven additional scan paths accounted for (six distinct images visually reviewed and one exact duplicate), under green-book/scanned-calculations:

- 03-chyba_je_zde.jpg — c021ccc2e48c4887f9a628ba4590e509b3bc8595; inconsistent signs while switching real and complex coefficients.
- 04-ne-PIQ1-reseni-ala-3-s-chybkou(ztratilo se f(bx)).jpg — 7a715b0b76f9b402194110ab6e86292f9f2ffc7b; missing f factor, parallel-vector branch.
- 05-rozpracovane-reseni-I-obecne-vektorove.jpg — c1cd5e4b9239c2e3d7cd3660f241e8ab24c70db8; pure-vector product/cross product; also requires zero dot product for pure product.
- 06-rozpracovane-reseni-II-skalarni-bez-sin-fi.jpg — cc9a45de29fc761f2aea94997cf9263ec0ba03b6; scalar/pure branches, reversed branch impossible for real difference. Correct radicand 1-(b1²+b2²+b3²).
- 07-rozpracovane-reseni-III-vektorove-zavisle-sin-fi-0.jpg — f01c0ef7d6905c87d9122c792eb25a5d87338c91; author's correction restores f(x)=±(a0²+b0²) with parallel vectors.
- chyba_je_zde.jpg — exact same blob as 03.
- kde_je_chyba.jpg — 4eccc841193da8a154fa406da6526ba7abb42f86; explicitly introduces a commuting complex imaginary factor j multiplying all B coefficients. Its sign changes the equation and rules out the pure/pure branch. The historical notes mix the two conventions.

## Real Hamilton reconstruction

Let A=(a0,a), B=(b0,b), P=(0,p), |p|=1, f real nonzero. Consider ONLY the reconstructed subproblem A²-B²=1 and AB=-fP, using real coefficients in both factors.

The scalar/vector conditions are:
a0²-|a|²-b0²+|b|²=1; a0 a=b0 b;
a0 b0=a·b; a0 b+b0 a+a×b=-fp.

Complete cases, with F=|f|:

1. a0=b0=0: a·b=0, a×b=-fp. Thus u=|a|²=(sqrt(1+4F²)-1)/2, v=|b|²=u+1. Construct by choosing any a perpendicular to p of length sqrt(u), and b=f(a×p)/u. This gives the required cross product and orientation.
2. a0 nonzero, b0=0: a=0, b=-fp/a0. Let u=a0², v=|b|²; u+v=1, uv=F². Exists iff 0<F<=1/2, u=(1±sqrt(1-4F²))/2.
3. a0=0, b0 nonzero: b=0; -|a|²-b0²=1 impossible.
4. Both nonzero: b=(a0/b0)a, |a|²=b0², |b|²=a0². Then F=a0²+b0² and 2(a0²-b0²)=1. Consequently a0²=(F+1/2)/2, b0²=(F-1/2)/2, requiring F>1/2. For any choices of signs, a=-f b0 p/F, b=-f a0 p/F. At F=1/2 this branch meets case 2; f=0 is separate (division algebra gives A or B zero).
All conditions are necessary and the constructions sufficient. For f=0 the real-difference solutions are B=0,A=±1 or A=0,B a pure unit quaternion.

## Golden ratio connection (conditional editorial finding)

In case 1 let x=v/u. Because v-u=1 and uv=F²,
x+1/x=2+1/F².
At F=1: u=phi^-1, v=phi, |B|/|A|=phi and x=phi².
The historical LC resonance equation omega² LC + 1/(omega² LC)=3 has exactly the same polynomial x²-3x+1=0 after choosing F=1. The reciprocal root corresponds to swapping the ratio, not another solution with v-u=1. This is a shared quadratic identity, NOT a derivation connecting the circuit's degrees of freedom to quaternion amplitudes. Perturbing F removes exact phi. Importance: an exact algebraic benchmark and possible comparison of normalization constraints; no number-theoretic or physical claim.

## Complex-prefactor falsification

The scan kde_je_chyba explicitly writes B_complex=jB, j²=-1, j central. Then A²-B_complex²=1 becomes A²+B²=1. If the complex product condition is interpreted after removing a common j as AB=-fP, the equations instead imply a0 a=-b0 b. Both pure vectors are impossible because -|a|²-|b|² cannot equal 1. Both scalar parts nonzero are impossible: b=-(a0/b0)a yields scalar AB=(a0/b0)(b0²+|a|²) nonzero. The two remaining cases are scalar/pure and pure/scalar, with scalar magnitude c=sqrt((1+sqrt(1+4F²))/2) and pure magnitude F/c. They exist for every F>0; fix signs/direction by AB=-fP. At f=0, either A=±1,B=0 or A=0,B=±1.

At F=1 their magnitudes are again sqrt(phi) and 1/sqrt(phi), but the factors are scalar and vector, not two orthogonal pure quaternions. This is a different branch/convention. If the intended target involves a square of A+jB rather than ordinary AB, the cross term is j(AB+BA), not 2jAB in general: orthogonal pure factors have AB+BA=0. No assertion is made that either reconstructed subproblem represents a Lorentz transformation, a valid original full biquaternion equation, or dynamical UBT. Recover the actual parent equations in the FTL-problem notebooks before any physical interpretation.

## Verification and disposition
Run python quaternion_salvage_checks.py (SymPy, executed locally; PASS). Verifies explicit solutions, reciprocal polynomial, complex-sign examples and anticommutator counterexample; completeness arguments are analytic above. No Lean compilation or CI performed. Store as algebraic benchmark; do not promote to physics. 34 scan paths not yet covered by analytical review, based on prior backlog 41 minus 7. The 115-page formal edition remains unchanged.
