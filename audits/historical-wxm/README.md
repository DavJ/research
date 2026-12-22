# Historical wxMaxima notebook audit — 2026-12-21

Scope: all six tracked .wxm notebooks at source revision
b45acc567cbaf7e3e1dd6e89285e6e8a874740d8. Originals are unchanged. This audit
reproduces and checks the central mathematics, not every interactive historical
cell. Maxima and Octave were not installed; the reproducibility route is a
portable Python translation and independent calculation, not a native batch run.

## Disposition

| Original file | Finding |
|---|---|
| FTL-problem/pauli12.wxm | Hamilton basis and induced Hermitian congruence verified; general symmetric matrix is not automatically a Lorentz transformation |
| FTL-problem/new_dev.wxm | All 25 table equations verified; reduced real system resolved previously; malformed late cell and wrong final square-root sign identified |
| FTL-problem/conversion_table_lorentz_to_biquats.wxm | Same 25 equations verified, reduced system agrees with the prior Lorentz reconstruction |
| FTL-problem/lorentz_transform.wxm | Standard boost and null wave confirmed; complex continuation is not transport above c; mixed-sign E12 is off the vacuum dispersion relation |
| A-field-cavity/num-sol.wxm | Wrong elliptic parameter and field identification; corrected loop-field contour reproduced and checked independently |
| ionospheric-transfer/ionospheric-transfer.wxm | Correct star-delta conversion; partial input equation omits loaded branch; full passive network transfer reconstructed |

Each source blob SHA is encoded and checked by historical_wxm_checks.py. The
first three FTL files extend the previous
[reconstruction](../../green-book-tex/LORENTZ_RECONSTRUCTION.md); they are
not independent discoveries of a new boost.

## 1. Lorentz and biquaternion notes

Use the original Hamilton matrices I=diag(i,-i), J=[[0,1],[-1,0]],
K=IJ. They satisfy I^2=J^2=K^2=-1 and IJ=K, JK=I, KI=J.
The Hermitian spacetime matrix is Q=t 1+i(xI+yJ+zK), using ct as t.
Its determinant is t^2-x^2-y^2-z^2. The actual action is

    Q' = gQC Q gCC = S Q S^dagger,  S=gQC.

For a real subluminal velocity vector beta, h=sqrt(1-|beta|^2)>0,
gamma=1/h, choose real a=sqrt((1+h)/(2h)) and d=beta/(2 h a).
With g=a+i(d_x I+d_y J+d_z K), the induced action is

    n = a^2-d.d = 1
    t' = (a^2+d.d)t - 2a d.x
    x' = n x + 2d(d.x) - 2a t d

and gives the standard boost. All 25 literal equalities in the common
table of new_dev.wxm and conversion_table_lorentz_to_biquats.wxm were
parsed, substituted into, and their rational residual numerators reduced
modulo h^2=1-|beta|^2. All zero, for 0<|beta|<1; rest is the removable
limit of the unsimplified expressions. This is stronger than checking
just the previously reduced five equations.

The five-equation reduction uses real (a,b,c,d)=(Ar,Ai,Br,Bi) with
a^2-d^2=1 and b=c=0 (invertible homogeneous system for b,c).
The final historical expression Bi1=sqrt(1-Ar1^2) must instead have
the magnitude sqrt(Ar1^2-1), with sign fixed by ad=beta*gamma/2.
A malformed cell 'ratsimp(k2_6[3][^2);' occurs before the remaining
exploratory eliminations. Those cells are not represented as a successful
native calculation. No alternative physical branch follows from relaxing
the real-component assumption inside a congruence.

### The historical FTL wave cell

Use units c=1 and k=2*pi/lambda. The notebook's E1 is

    E1 = exp(i K_minus (t-x)),  K_minus=k*gamma*(1-beta).
    E2 = exp(-i K_minus (t-x)).
    E13 = exp(-i K_minus (t+x)).
    E12 = exp(i (K_plus t - K_minus x)), K_plus=k*gamma*(1+beta).

E1/E2/E13 have null phase covectors, even after formal complex
continuation. For real beta>1, gamma is imaginary on either square-root
branch. E1 is then an exponential envelope, not a real-frequency
oscillatory particle mode; its contours still follow t-x=constant.
It is not a globally bounded finite-energy plane wave. E12 instead has

    K_plus^2-K_minus^2 = 4 k^2 beta/(1-beta^2).

Except beta=0 (or k=0), E12 fails the 1+1 vacuum wave equation. A ratio
of formal complex phase coefficients is not energy, group, or front
velocity. None of the plots implements mode conversion or quantum
bifurcation; any such mechanism needs an independently specified
dynamical equation and causal observable. This is a falsification of
these particular ansatzes, not every conceivable extension.

## 2. Circular current loop: wrong elliptic argument

The function named Az in A-field-cavity/num-sol.wxm is the normalized
axial magnetic-flux density B_z/(mu0 I), not the axial component of a
vector potential. Indeed in an axisymmetric circular filament gauge the
potential has an azimuthal component, and the axis value of the written
formula is a^2/[2(a^2+z^2)^(3/2)], exactly the axial field divided by mu0 I.

For radius a and cylindrical coordinates (r,z), set
D=(a+r)^2+z^2, delta=(a-r)^2+z^2 and m=4ar/D. The corrected formula is

    Bz/(mu0 I) = [K(m) + (a^2-r^2-z^2) E(m)/delta] / (2 pi sqrt(D)).

The source instead passes sqrt(m) into elliptic_kc and elliptic_ec.
Maxima's historical 5.34.1 manual defines these in terms of parameter m,
not modulus k. See the [historical manual](https://sources.debian.org/data/main/m/maxima/5.34.1-2/doc/info/maxima_16.html)
and the [current manual](https://rtoy.github.io/maxima-website/docs/manual/Elliptic-Functions.html).
Both the incorrect-argument and corrected-argument variants reduce to
the correct value on the axis, so an on-axis check alone cannot catch
the mistake.

For a=1, an independent Biot-Savart quadrature is

    Bz/(mu0 I) = (1/(4 pi)) integral_0^(2 pi)
       (1-r cos(theta)) / (1+r^2+z^2-2r cos(theta))^(3/2) dtheta.

The corrected elliptic formula agrees to absolute tolerance 1e-9
at all eight checked points (including inside/outside the loop and near
the filament without touching it). The original largest absolute error
on that particular dimensionless sample is 0.028724769.

The notebook integrates Bz from z=0 to a trial Z; for a=1 the target
set by r=0, Z=1 equals 1/(2 sqrt(2)). The corrected root Z(r) for r<1
is unique at the sampled radii because the direct integrand is positive.
Existence at these radii is bracketed numerically. A source-free
magnetostatic scalar-potential difference has precisely this integral
(up to conventional sign and normalization). On the interior portion of
the midplane the radial field vanishes by symmetry, so it is a
scalar-potential contour, not an electromagnetic cavity boundary,
light-bending mechanism or free-energy device. The thin wire r=1,z=0 is
singular; do not extend the solver through it.

| r/a | corrected Z/a | historical argument Z/a |
|---:|---:|---:|
| 0 | 1.000000 | 1.000000 |
| 0.25 | 0.976257 | 0.895578 |
| 0.50 | 0.900896 | 0.808682 |
| 0.75 | 0.756355 | 0.668475 |
| 0.90 | 0.612469 | 0.533344 |
| 0.99 | 0.478818 | 0.406782 |
| 0.999 | 0.461221 | 0.389783 |

Near the axis, the regular axisymmetric harmonic expansion of B_z is
B_z(r,z)=B_z(0,z)-(r^2/4) partial_z^2 B_z(0,z)+O(r^4).
Integrating then solving the fixed integral condition gives
Z(r)=1-3r^2/8+O(r^4) for a=Z(0)=1, consistent with the corrected
r=0.1 result 0.996242350. It also provides a useful regression test.
The source Newton method has no safeguarded bracket and uses global f/df;
the corrected numerical reproduction uses a bracketed scalar solver.
The historical plotting cell also uses a list of Z values alone rather
than the explicitly paired radius list; its X grid has 100 entries while
the Z loop has 1000. No native plotting is claimed.

## 3. Ionosphere: reconstruct the full loaded circuit

This is an audit of a lumped-element ansatz, not a validation of an
ionosphere propagation model. Put s=i omega for sinusoidal response,
C1=Ci1, C2=Ci2, C0=Ci0, Ca=C01, Cb=C02, G=1/Ri0,
and L=Li. Assume positive component values. The star elements are

    Z1=1/(s C1), Z2=1/(s C2), Z3=1/(G+s C0).

The three delta formulas (Z10, Z12, Z20) in the source are correct:
Z12=Z1+Z2+Z1 Z2/Z3 and analogous cyclic forms. Symbolic elimination
of the central node gives exactly the same two-port admittance matrix.

The worksheet's Z02(omega,C01) has the wrong formal argument C01
but uses free C02; U1 calls the three-argument Z3 with five arguments
and leaves the proposed Thevenin impedance unfinished. Equating an
impedance to the bare number 1 selects an arbitrary unit-dependent
threshold, not a resonance criterion.

Let Csum=C0+C1+C2, Qc=Ca*Csum+C1*C0.
The reduced expression in the worksheet is precisely

    Ypart = s Ca + 1/Z10
          = s [G(Ca+C1)+s Qc]/[G+s Csum].

Its nonzero root with no source inductor is s=-G(Ca+C1)/Qc<0,
a real relaxation rate rather than a real angular resonance. With the
inductive admittance 1/(s L), its zero has numerator

    P(s)=L Qc s^3 + L G(Ca+C1)s^2 + Csum s + G.

All coefficients are positive; cubic Routh-Hurwitz follows since
a2*a1-a3*a0=L G C1(C1+C2)>0. Thus the partial denominator is Hurwitz,
not an instability. But this is not the full input equation: the
loaded branch through Y12 was omitted.

For a resistive load G0=1/Rload>0, the full admittance looking into
node 1 (excluding source inductor, including shunt Ca) is

    Yin = s Ca + Y10 + Y12*Yout/(Y12+Yout)
    Yout = G0+s Cb+Y20, Yij=1/Zij.

For source voltage U driving through L, the exact transfer is

    H(s)=V2/U = s^2 C1 C2 / det M(s)

    M(s) = [[1+s^2 L(Ca+C1), -s^2 L C1, 0],
            [-s C1, G+s Csum, -s C2],
            [0, -s C2, G0+s(C2+Cb)]]

The reconstructed determinant has degree four. Cramer's rule and the
independent delta reduction yield the identical result symbolically.
At DC H tends to zero; at high frequency H=O(s^-2) for positive L and
capacitances. Both the original star circuit and transformed network
are passive. For strictly positive G/G0, the stored energy
E=(L I_L^2+Ca V1^2+C1(V1-VI)^2+C0 VI^2+C2(VI-V2)^2+Cb V2^2)/2
is positive definite in the four state variables and in the unforced
circuit dE/dt=-G VI^2-G0 V2^2. An imaginary-axis mode would need VI=V2=0;
the middle KCL forces V1=0 for nonzero frequency and the other equations
then force I_L=0. At zero frequency the inductor equation forces V1=0,
and all states again vanish. Therefore every natural mode decays for
these strictly positive parameter assumptions. A sweep of 50 seeded
positive parameter sets additionally confirms stable numerical roots.

An actual receiving-antenna/plasma model would require calibrated
distributed or dispersive parameters, boundary conditions and
comparison against measurements; no physical ionosphere claim follows
from this simple circuit.

## 4. Reproduction and priorities

From the repository root:

    python audits/historical-wxm/historical_wxm_checks.py --root .

Local run: Python with SymPy 1.14.0, SciPy 1.17.0, NumPy 2.3.5,
all assertions passed. See results.txt for numerical output.
Six original blob hashes verified. No GitHub Actions, Lean, native
Maxima or Octave run; no source files edited. This is an analytical
audit, not line-by-line execution of each interactive cell.

Retain: exact Lorentz table, corrected field/contour solver, full
passive-circuit transfer, and their test oracles. Reject the unsupported
physical conclusions, not the historical mathematical work.
Next: two Mathcad files and the 1998 FFT/NMR source archive.
