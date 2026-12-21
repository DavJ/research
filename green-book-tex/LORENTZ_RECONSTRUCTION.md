# Completion of the historical Lorentz-to-biquaternion calculation

Editorial reconstruction, 2026-12-21. This is a result about the historical
equations, not a new physical theory. Sources at revision
`04ae8933302a2593eab7594906c03edd516ae09b`:
`FTL-problem/new_dev.wxm`, `FTL-problem/conversion_table_lorentz_to_biquats.wxm`
(explicit reduced system), and `FTL-problem/pauli12.wxm` (matrix representation
and full Lorentz target). Complements `QUATERNION_SALVAGE.md`.

## 1. Complete reduced system

Let a=Ar, b=Ai, c=Br, d=Bi, all real, and beta=bx. For |beta|<1 let
gamma=(1-beta^2)^(-1/2). The explicit five equations are

```
b^2-c^2 = 0
a^2-d^2 = 1
bc-ad = -beta*gamma/2
ac+bd = 0
dc+ab = 0
```

The last two form a homogeneous linear system for (c,b) with matrix
[[a,d],[d,a]] and determinant 1, by the second equation. Therefore b=c=0
necessarily; the first equation then holds. It follows that

```
ad = f(beta) = beta*gamma/2
(a^2+d^2)^2 = (a^2-d^2)^2+4a^2*d^2 = gamma^2
a^2 = (gamma+1)/2
d^2 = (gamma-1)/2
a = +/-sqrt((gamma+1)/2)
d = beta*gamma/(2*a)
```

The signs are linked, and beta=0 gives a=+/-1, d=0. This exhausts the real
solutions of the five equations. The reconstructed f is signed; if the minus
sign is absorbed into the definition of f, its convention changes accordingly.
Writing eta=atanh(beta), the biquaternion is

```
g = +/-(cosh(eta/2) + i*I*sinh(eta/2)).
```

Here i is the commuting complex unit and I is a Hamilton quaternion unit,
I^2=-1. This is the ordinary Lorentz boost spin representative.

## 2. Arbitrary spatial direction, original conventions

Use the Hamilton matrices in pauli12.wxm, I=diag(i,-i),
J=[[0,1],[-1,0]], K=[[0,i],[i,0]]. The spacetime vector is
Q=ct*1+i*(x*I+y*J+z*K). The original action is
gQC Q gCC, where QC flips the Hamilton units, and CC conjugates complex
coefficients. In this matrix representation gCC=(gQC)^dagger.

For a real three-velocity vector beta with norm <1, let
g=a+i*(dx*I+dy*J+dz*K), with a^2=(gamma+1)/2 and
p=(dx,dy,dz)=gamma*beta/(2*a). Its norm is
n=a^2-p.p=1. The induced four-dimensional matrix is

```
L00 = a^2+p.p
L0j = Lj0 = -2*a*p_j
Lij = n*delta_ij + 2*p_i*p_j
```

Consequently L00=gamma, L0j=-gamma*beta_j, and
Lij=delta_ij+(gamma-1)*beta_i*beta_j/|beta|^2 (at rest use the continuous
identity limit). The accompanying SymPy script verifies this action on all
four Hermitian basis matrices, the determinant of g, and the general identity
L^T diag(1,-1,-1,-1) L = n^2 diag(1,-1,-1,-1), before imposing n=1.

Uniqueness for any fixed target boost with det(g)=1: if two nonsingular matrices
S=gQC and S0 implement the same action on every Hermitian Q, then
U=S0^(-1)S satisfies U Q U^dagger=Q for all such Q. Choosing Q=1 implies U
is unitary, so U commutes with every Hermitian matrix. Thus U is a scalar
phase, det(U)=1 forces U=+/-1. The two sign representatives are exhaustive.

## 3. Distinction from the isolated quaternion subproblem

The real-quaternion split g=A+iB on the actual boost has A=a and B=d*I.
In particular A^2-B^2=a^2+d^2=gamma, not 1 (except at rest).
The actual norm condition is g*gQC=1. The isolated system A^2-B^2=1,
AB=-fP in the scan salvage ledger has other algebraic branches but is
not the original Maxima boost system; it cannot establish a second
physical Lorentz branch. At |f|=1/2 the actual boost is regular
(|beta|=1/sqrt(2)). At |f|=1 the original boost also gives golden-ratio squared amplitudes:
|beta|=2/sqrt(5), gamma=sqrt(5), a^2=phi and d^2=1/phi, where
phi=(1+sqrt(5))/2. This is simply one regularly parametrized boost,
not a distinguished or quantized physical velocity.

## 4. FTL boundary

At |beta|=1 the target gamma diverges. At real |beta|>1 the analytically
continued RHS of the third reduced equation is nonzero imaginary, while
its LHS is real; no real coefficient solution exists. More generally the
congruence S Q S^dagger preserves positive definiteness when S is invertible,
and det(Q) is preserved for det(S)=1. It cannot map the future timelike
rest vector to a spacelike vector. This is a no-go within the stated
representation, not a statement about every conceivable spacetime theory.

## 5. Reproduction

Run `python green-book-tex/lorentz_reconstruction_checks.py` from the repository
root with SymPy installed. Exact symbolic checks passed locally using SymPy
1.14.0. No Lean compilation or PDF regeneration was performed in this step.
