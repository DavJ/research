# Bloch solver errata — original thesis, pp. 11–15

22 December 2026. Follow-up to the [computational archive audit](README.md).
The source files remain unchanged. This erratum distinguishes mathematics,
printed sign inconsistencies and implementation errors.

## Provenance

Original Word 95 document:
[WORD/KAPIT2.DOC](https://github.com/DavJ/research/blob/0e48b0571b951a834b8b118a105e24c2e4356b50/thesis-1998/DIPLOMKA/WORD/KAPIT2.DOC)
(Git blob ee4952a65f68256a7a2e99b235135a2b33e9d27d).
The original chapter was retrieved byte-for-byte, opened with LibreOffice,
and the equations on pp. 13–15 visually inspected in the PDF rendering.
The appendix C source listing (PØÍLOHAC.DOC, blob
4b97f152dc665b20c1a9a461368ea858ce62a7d7) confirms the same code expressions
as the archived ANALYT.HPP. Source title: Interaktivní počítačový model
procesu zobrazování pomocí magnetické rezonance (David Jaroš, 1998).

## 1. Correct foundation

Let q=(u,v,m)=(Mx',-My',Mz')/M0, tau=gamma B1 t,
alpha=1/(gamma B1 T1), beta=1/(gamma B1 T2), delta=Delta omega/(gamma B1).
This normalization assumes M0 and B1 nonzero. The thesis first uses
unnormalized u,v in (2.12), and scales by M0 in the initial conditions.

The dimensionless differential system in (2.12) is correct:

    q' = K q + f
    K = [[-beta,-delta,0],[delta,-beta,-1],[0,1,-alpha]]
    f = [0,0,alpha]

The characteristic polynomial on p. 13 is exactly det(pI-K):

    P(p)=(p+alpha)(p+beta)^2+(p+beta)+delta^2(p+alpha).

The stationary D vector on p. 14 satisfies K D + f = 0 identically.
The Cardano radical expressions x, phi and y^2 on p. 14 also agree with
the depressed cubic. Substituting p=z-(alpha+2 beta)/3 gives
z^3+3 phi z-2x=0, with y^2=x^2+phi^3. These identities were tested
symbolically, not merely numerically.

## 2. Two mathematical sign inconsistencies in the printed solution

**Root/decay-rate convention, pp. 13–14.** The factorization on p. 13
and the solution (2.13) use a,b as decay rates:

    P(p) = (p+a)((p+b)^2+s^2)
    q(tau)=A exp(-a tau)+(B cos(s tau)+C sin(s tau)/s) exp(-b tau)+D.

But the Cardano formulas on p. 14 produce eigenvalues a_e,b_e
(the real part of the latter pair when conjugate); the roots of P
are a_e and b_e +/- i s. They have negative real parts for positive
alpha,beta. Therefore the rates in the rest of the derivation must be
a=-a_e and b=-b_e, not a_e,b_e. This sign discrepancy is present in
the printed mathematics itself.

The old C++ instead applied negative tau globally, which makes the
exponentials decay but also reverses the sine term. Given its C formula,
this causes the entire initial derivative to be -R(q0) rather than R(q0).

**Second sign, p. 15.** The numerator of A_Mz' contains the term
-(m0 a-alpha)((beta-a)^2+delta^2). The correct sign is PLUS:

    A_z = [a u0 delta + a v0 (beta-a)
           + (m0 a-alpha)((beta-a)^2+delta^2)] / vartheta
    vartheta = a ((b-a)^2+s^2).

Proof: from the normalized system,
Q(p)=(pI-K)^(-1)(q0+f/p). For a nonzero simple pole -a,
its residue A is

    A = adj(-a I-K)(a q0-f) / [a P'(-a)].

Here P'(-a)=(b-a)^2+s^2. Expanding the adjugate yields exactly
the printed A_u and A_v numerators and the corrected A_z numerator.
The symbolic comparison verifies all three. No additional sign
change is needed in B=q0-A-D or C=K q0+f+a A+b B.

## 3. Implementation-only defect and test

The thesis explicitly requires complex arithmetic for these constants.
The C++ code nevertheless uses a real square root for y. Use a complex
square root, including when the discriminant is negative. The original
Cardano branch rule was retained in the trial, not proven for every
degenerate parameter value.

Changes made only to a temporary copy of ANALYT.HPP:

1. After roots(), negate a and b (convert eigenvalues to decay rates).
2. Set TAU=w1*t rather than TAU=-w1*t.
3. In A[2], change the sign of (m0*a-alpha)*(pow((beta-a),2)+deltaSQ)
   from minus to plus.
4. Calculate y with complex sqrt instead of real sqrt.

Recompile the actual legacy numerical kernel with the archive audit
compatibility shims. Compare against the independent affine matrix
exponential reference. The same 500 seeded samples are used for each
variant: T1,T2 log-uniform from 0.1 to 10 seconds, detuning ratio
delta uniform from -3 to 3, t from .01 to 2 s, M0=1, gamma B1=1 rad/s,
and independently sampled initial magnetization. Pass if L2 error <= 1e-8.

| Trial | Pass | Finite mismatch | Nonfinite |
|---|---:|---:|---:|
| Consistent decay-rate convention only | 0 | 487 | 13 |
| Decay rates + A_z numerator sign | 487 | 0 | 13 |
| Decay rates + A_z sign + complex sqrt | 500 | 0 | 0 |

Maximum passing absolute L2 error in final trial: 1.09428e-12.

Reproduce with:
```sh
python audits/thesis-1998/bloch_errata_checks.py --root .
```

See [actual test output](bloch_errata_results.txt).
Requires NumPy, SciPy, SymPy and g++.

## 4. Scientific conclusion and remaining limits

The differential model, characteristic polynomial, Cardano radicand,
steady-state vector, and residue method are sound. The source of two
errors is already in the printed formulas, not exclusively a compiler
or implementation problem. The original analytical method is salvageable.

The tests do not establish correctness at repeated poles, zero M0,
zero RF or arbitrarily ill-conditioned parameter values. The trial
still normalizes by B1 and M0 and divides by s and root gaps. Keep
the original zero-RF branch and use the affine matrix exponential
for a robust general solver, particularly near degeneracy.
Do not treat this trial as a validation of clinical imaging, the full
GUI, or the historic pulse-to-image results. No historical file was
edited and no historical EXE was run.
