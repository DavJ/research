# 1998 NMR imaging thesis — computational archive audit

22 December 2026. Source revision: d1398ba071e24d3da974afbfd477b515dc349d3a.
This closes the planned analytical inventory of the two historical Mathcad
worksheets and core FFT/NMR algorithms, continuing the
[wxMaxima audit](../historical-wxm/README.md). The 1998 files are unchanged.
The 32 selected source/data blobs in sources.tsv were retrieved and all Git
SHA-1 values verified byte-for-byte, including legacy text encodings.

**Verdict:** salvageable working numerical research. The independently compiled
FFT and zero-RF Bloch kernels work on the tested domain. The driven Bloch
closed-form implementation fails and must not be used for new simulations.
The original binary synthetic phantom and complex data remain readable.
This is not verification of the full 1998 thesis, Borland/VCL applications,
all Word/Help/ZIP files, old installers, or a clinical/diagnostic product.
No archived executable was run.

**Follow-up erratum:** [BLOCH_ERRATA.md](BLOCH_ERRATA.md) compares the original
printed Chapter 2 against the C++ implementation. Two mathematical sign
corrections and complex square-root handling recover the historical closed
form in 500 nondegenerate test cases; the original solver remains unchanged.

## Results summary

| Item | Status |
|---|---|
| PREVCHAR.MCD | Original 8 contrast curves recovered; stable a=1 extension |
| T1FREQ.MCD | All 6 historical empirical fits reproduced; no new tissue measurements |
| FFT2/FFT2.HPP | Compiled historical 2D real FFT passes reference comparisons |
| IFFT2~1/FFT2.HPP | Compiled historical 2D forward/inverse passes reference comparisons |
| DIPL3/FFT2.HPP | Compiled historical complex 2D/3D forward/inverse passes |
| DIPL3/ANALYT.HPP: solut0 | 32 zero-RF trajectories match matrix exponential |
| DIPL3/ANALYT.HPP: solut1R | **FAIL (reproducible): reversed initial derivative, nonfinite roots** |
| Reference affine Bloch evolution | 100 semigroup and contraction cases pass |
| FANTOM2D.BOD/NMR/CPL | Original files decoded, coherent 64x64 synthetic phantom |
| SIGNÁL2D.CPL | Original 16x16x16 complex data: phase-corrected 3D inverse matches NumPy |

The tests intentionally assert detection of the known failure; passing the
audit is not a pass of solut1R.

## 1. Mathcad

### PREVCHAR.MCD — nonlinear intensity display transfer

The exact worksheet function is

    y(a,x) = log(1+(a^127-1)x) / log(a),  0<=x<=1, a>0, a!=1.

The eight plotted parameters are a=1.001,1.01,1.02,1.05 and
a=0.999,0.99,0.98,0.97. This formula occurs in DIPL3/IMPROC~1.CPP in
Histogram/hisLog with N_SHADES-1 in place of 127. It is an intensity
display map, not a histogram equalization algorithm.

For n=127 and y_n defined by the equivalent formula, y_n(a,0)=0,
y_n(a,1)=n. Its derivative is

    dy/dx = (a^n-1) / [log(a)(1+(a^n-1)x)] > 0.

The second derivative has sign -sign(log(a)): concave for a>1 and
convex for 0<a<1. The removable singularity a=1 is exactly y=nx
(by expansion or l'Hopital). Stable evaluation for a close to one:
log1p(x*expm1(n*log(a)))/log(a). A robust implementation is in the
audit script, together with all original parameter curves and endpoints.
The historical C++ formula can divide by zero at a=1; this audit does
not change that GUI code.

### T1FREQ.MCD — empirical relaxation-vs-frequency worksheet

The literal model is T1(f,i)=A_i (f_MHz*10^6)^B_i, with six coefficient
pairs (i=1..6). The graph uses i=1,2,3,5,6 (index 4 is omitted, no
reason inferred). The graph legends identify the five plotted
curves in that order. Coefficients and values are recovered from the
original Mathcad encoded equations, not refitted. At 64 MHz:

| i | A_i | B_i | T1 model [s] |
|---:|---:|---:|---:|
| 1 | .00362 | .3082 | .921665 |
| 2 | .00152 | .3477 | .787141 |
| 3 | .000455 | .4203 | .868858 |
| 4 | .001300 | .3618 | .867400 |
| 5 | .0113 | .1743 | .259236 |
| 6 | .00745 | .2488 | .652130 |

These are historical, unit-dependent empirical model predictions, not
present clinical reference values. No source measurements or fit
uncertainties were verified. The curve at f=0 is merely a mathematical
extrapolation; do not infer physiological behavior. Both worksheets'
formulas were reproduced without native Mathcad execution.

## 2. FFT recovery, not just a rewritten equivalent

The three actual historical FFT headers were copied from verified
source bytes into temporary build directories. With C++17 g++ they
were compiled directly, using small platform compatibility headers
(WORD/BYTE, std::complex<double>, obsolete Borland headers, and safe
temporary allocation). No FFT butterfly or bit-reversal line was edited.
The compatibility layer replaces legacy allocation; it does not test
Borland allocation or binary ABI behavior.

The three stages use radix-two time decimation (DIT) and separable
axis passes. The 2D/3D forward convention is the unnormalized DFT
with negative exponent; inverse uses positive exponent and divides
by the product of lengths. Earlier prototypes accept real input for
the forward FFT; the final imaging version accepts complex input.

Results: 33 transform comparisons across 19 tested shape/version
combinations, with seeded random data including non-square/rectangular
and non-cubic shapes, and singleton axes. Forward comparisons and
inverse roundtrips against NumPy plus Parseval normalization pass.
Maximum absolute forward difference is 2.48e-13 in this test suite.
The modern bridge rejects non-powers of two rather than relying on
the historical order(N) logarithmic rounding macro.

Limits: original functions take powers-of-two orders and use WORD
dimensions/indexes. Large orders can overflow historical integer/
dimension types; no general arbitrary-size or native-machine performance
claim is made. The old allocator has an explicit acknowledged leak
on partial failure; the GUI I/O and allocations are not production
hardened. In 3D the input/output must not alias during initial bit reversal.

## 3. Crucial scientific defect in the RF-on Bloch solution

The source uses u=Mx/M0, v=-My/M0, m=Mz/M0, normalized time
tau=gamma B1 t, alpha=1/(gamma B1 T1), beta=1/(gamma B1 T2),
delta=dB0/B1. From the source's own C[0..2] derivative expressions,

    q' = R(q) = [-beta*u-delta*v,
                 delta*u-beta*v-m,
                 v+alpha*(1-m)].

The sign convention agrees with solut0 in the zero-drive limit.
The steady-state vector D in the source satisfies R(D)=0.
The compiled solut0 agrees with independent affine matrix-exponential
evolution for 32 cases, including absolute time, off-resonance and
relaxation variation.

But the original solut1R sets C=R(q0)+a*A+b*B and TAU=-gamma*B1*t.
After substituting positive tau=gamma*B1*t its returned expression is

    q(tau)=A exp(a tau)+(B cos(s tau)-C sin(s tau)/s) exp(b tau)+D.

Consequently, when the coefficients are finite,
q(0)=A+B+D=q0 but q'(0)=a*A+b*B-C=-R(q0).
It therefore violates the stated differential equation at the very
start, except at stationary points. This is a structural algebraic
counterexample, not merely a numerical roundoff issue.
Changing this sign alone is not certified to repair the other
transient coefficients.

A second defect is the real square root applied to a cubic
discriminant expression which can be negative even though the
physical evolution is real and finite. For positive normalized
alpha=4, beta=1, delta=.1, a modern compilation of the original
roots/solut1R returns nonfinite components. The formula additionally
has singular divisions for s=0, repeated-root denominators, and
normalizes by M0 and B1; the central signal code separately selects
solut0 at B1=0, but other degeneracies still need treatment.

### Reproduced counterexample

Dimensionless gamma B1=1, delta=0, alpha=1, beta=2, M0=1,
initial M=(.2,-.1,.8). Finite difference at t=1e-7 gives

    historical dM/dt  = (+.40000004, -.99999957, -.30000103)
    reference dM/dt   = (-.39999996, +.99999991, +.29999993).

At t=1, original M=(.397468,.302498,-1.147480), while the
reference gives (.027067,.339385,.784074); L2 error 1.96709.
This example tests the source model, not a real MRI experiment.

### Replacement: real affine generator, no cubic root branch handling

For physical M=(Mx,My,Mz), w0=gamma*dB0 and w1=gamma*B1,

    G = [[-1/T2,  w0,      0],
         [-w0,   -1/T2,    w1],
         [0,     -w1,     -1/T1]]
    b = (0,0,M0/T1)
    H = [[G,b],[0,0]]
    (M(t),1)^T = exp(t H) (M(0),1)^T.

This representation is valid for piecewise constant fields per the
original signal sampling model. It has no division by M0/B1, no
cubic-discriminant branch selection and handles degenerate rates.
For two trajectories with the same parameters, their difference
deltaM has d||deltaM||^2/dt =
-2((deltaMx^2+deltaMy^2)/T2+deltaMz^2/T1). Hence, for T1,T2>0,
the norm contracts at least as exp(-min(1/T1,1/T2)t).
The reference uses scipy.linalg.expm and passed 100 seeded semigroup
and contraction checks. This is a portable mathematical reference,
not a clinical simulator or an assertion of physical validity for
arbitrary uncalibrated data.

The original program separates free evolution, constant-field drive,
phase/frequency encoding, sample integration, and image reconstruction.
SIGNAL.CPP's AddSignal0 readout assumes zero RF for detection.
For repeated acquisitions different initial conditions are explicitly
selected (reset versus recurrent), so rebuilding whole pulse sequences
will need to preserve their state semantics. GetImage33D/GetImage32D
ignore their pointer arguments and read/write global buffers; a portable
interface should pass explicit arrays. Full pulse-sequence/coil/noise
modelling and original GUI integration are beyond this numerical audit.

## 4. Actual 1998 archived synthetic data

The original records are little-endian Nx,Ny,Nz as three 16-bit integers,
followed by data in [z][y][x] order. Their observed lengths agree with the
source code in BODYED1/IO_DATA.CPP and DIPL3/MATRIX~1.CPP:

- NMR: three little-endian float32 values T1,T2,M0 per voxel.
- CPL: pairs of little-endian float64 (real, imaginary) per voxel. File
  format does not encode whether the array represents signal or image.
- BOD: 256 lookup rows of 1-byte index and 20-byte name, then 1-byte
  tissue index plus float32 temperature per voxel.

FANTOM2D.{BOD,NMR,CPL} share dimensions 64x64x1. Two classes have
1941 and 2155 voxels; labels and material parameters are consistent
by voxel. Direct magnitude of FANTOM2D.CPL correlates with the
binary M0 tissue mask at Pearson r=0.972651025; this is descriptive
evidence that it is likely an already reconstructed image, not
proof of a data-generation pipeline. Do not apply a second IFFT
by default. The binary source itself does not contain a type tag.

SIGNÁL2D.CPL has shape 16x16x16 (the name alone does not determine
encoding mode). Applying the 3D phase correction and inverse provides
a reproducible mathematical reconstruction; the legacy kernel matches
NumPy and the forward roundtrip. A possible original application mode
could be separate 2D slices, so the 3D reconstruction is a stated
interpretation, not an assertion of the original sequence.

The legacy centering factor for an axis of length N is
exp(i*pi*(1/N-1)*k). For DFT readout from coordinates j-(N-1)/2,
signal samples acquire the conjugate of this factor; multiplying
by the legacy factor restores the ordinary DFT before inverse.
The audit verifies this identity on synthetic rectangular and 3D
data as well as running a transform of the archived complex array.

![Recovered synthetic phantom and one reconstructed slice](phantom.png)

Left: original M0 phantom; middle: archived complex magnitude;
right: central slice of the 16^3 phase-corrected 3D interpretation.
Each panel is independently scaled for display. These are artificial
test data, not patient images.

## 5. Reproduction and disposition

From checkout root:

    python audits/thesis-1998/audit_checks.py --root .

Optional plot regeneration:

    python audits/thesis-1998/audit_checks.py --root . --figure phantom.png

Dependencies: g++ C++17, Python 3, NumPy, SciPy (Matplotlib only for
figure). See results.txt and sources.tsv. Local run used NumPy 2.3.5,
SciPy 1.17.0, g++ in the execution environment. No GitHub Actions
or native Mathcad/Borland GUI execution.

Retain: historical display formulas, FFT headers as numerical
regression fixtures, on-disk format readers, synthetic phantom,
zero-drive Bloch baseline and the stable affine reference.
Quarantine solut1R from any future numerical application until repaired
and revalidated. If developing modern MRI simulation or radiology tools,
start from the stable reference and validated forward/reconstruction
benchmark, not the archived executables.

The historical mathematical scans (161 paths), six wxMaxima notebooks,
both Mathcad worksheets and the central thesis FFT/NMR numerical core
have now been reviewed/checked at the stated levels. Not all ancillary
binary documents, UI modules, installers, example pulse files and
archived ZIP contents were exhaustively interpreted. Original sources
remain preserved for further work.
