# Coordinate and gradient duality salvage — 2026-12-21

Scope: visually reviewed twelve previously pending images under green-book/something-insane/002.jpeg through 013.jpeg on the transcription branch. Pinned blob SHAs in inventory.tsv; original images and PDF unchanged. This is analytical triage, not a literal transcription.

## Scan ledger

- 002 c2a8705fe38b181adbf1cfbed2c534af09a0c191: logarithmic derivative and exponential integration for g=dx/dx'. Read final sign as +mu J/A'; top line has overwriting.
- 003 9b51b1c360cdf4269a0f197cd2d6890f557c195d: integral for x' and substitution of A' from the static source equation.
- 004 ddaa3333d85d46a39087a2a697a4394d4cda139c: 2D component Poisson equations and expanded scalar chain rule; indices overwritten.
- 005 1c27894aecba363d467441453b6bb899e0e83892: separated coefficients X_i(x)Y_i(y); some factors in first derivative terms missing or ambiguous.
- 006 6fe662f138c6d4ddbf03b5789ab554023267168b: symmetric separated forward coordinate map; invalid elementwise inverse derivative in coupled variables.
- 007 b1fc3c89f5a2409e56e2973b3c986c78724c8e2e: alternative separated inverse map; notes transcendental equation difficulty.
- 008 909460d77fe2b40ef505420385642af4481ee264: reciprocal separable map and derivatives; missing factor derivatives in lower expressions.
- 009 1ae667ed9763ad5881832f7b5ad527af9d51afca: substitutes reciprocals of partial derivatives as inverse Jacobian entries, invalid in general; some missing powers.
- 010 6c8cde93f9509c8cc2b3b2f6133e2850ee00eef5: differentiates separated coefficients; introduces D_x=A_x, D_y=A_y and attempts to invert the Laplace equation.
- 011 cf9b3bd6a18a50d0364131ee912b828dc869304b: trace condition for the inverse derivative map; reciprocal derivative manipulation is not generally valid, but zero-trace conclusion can be repaired under a 2D invertibility assumption.
- 012 00e22c26ba721e7920f7c68cc3e0f87f2a7ddfe2: author recognizes second derivatives of inverse functions are not reciprocals; example y=x^2 (first derivative appears written incorrectly, second derivative correct).
- 013 27f5bfe0aef4b8cadfc9a1fc1cadc1a01ab04483: attempts to rewrite differential equation via reciprocal derivative and direct substitution; no general solution established.

## 1D reduction (editorial completion)

On a connected interval where A' != 0, A''=-mu J and g'/g=mu J/A' imply (g A')'=0. Hence g=C/A' for C!=0, and x' = A/C + constant since dx'/dx=1/g. This is a field-adapted chart, not a source-free physical field. A'=0 is a chart obstruction. In the example A=x^2 (x>0), u=A, the transformed scalar metric is h_uu=1/(4u). The ordinary second derivative vanishes, but the covariant scalar Laplacian is still 2. A component of a vector potential is not automatically a scalar under arbitrary coordinate changes, so this is strictly the scalar comparator.

## 2D Jacobian repair

If M=D(x',y')/D(x,y), the inverse is the matrix inverse M^-1, not the transpose of the entrywise reciprocal. For all entries nonzero, the diagonal of M*(entrywise reciprocal of M)^T is (2,2), so it cannot be the identity. For the separated map in scan 006, u=X(x)Y(y), v=X(y)Y(x), det M = X'(x)X'(y)Y(x)Y(y)-X(x)X(y)Y'(x)Y'(y); require det M != 0. For scalar A and an inverse map F, H(A composed F)=DF^T H(A) DF + sum_i A_i H(F_i). The full component/covariant transformation is additionally needed for a vector potential. Any smooth invertible coordinate map pulling back a flat metric still gives zero Riemann curvature.

## Gradient-coordinate duality (editorial result, prompted by 010–011)

Let A be a real C^3 scalar function on an open subset of R^2 with nonsingular Hessian H. Set p=A_x, q=A_y. The inverse function theorem yields a local inverse x(p,q), y(p,q). Define L(p,q)=px+qy-A(x,y). Then dL=x dp+y dq and H(L)=H(A)^-1 (evaluated at inverse points). Convexity is NOT required for this local stationary Legendre transform; no global convex conjugate claim.

In precisely two dimensions trace H^-1=trace H/det H. Therefore if Delta A=S(x,y), then
Delta L = S(grad L)*det H(L).
In particular harmonic A with invertible Hessian gives harmonic L. This recovers the zero-trace inverse-map intuition on scan 011, despite the erroneous intermediate elementwise inversion. Example A=x^2+xy-y^2 gives L=(p^2+pq-q^2)/5. For nonzero source the transformed equation is generally nonlinear, not source-free. Singular Hessians (e.g. affine A) cannot be used as gradient coordinates. In 3D the corresponding identity is sigma_2(H(L))=S(grad L)*det H(L), not Delta L=0 in the source-free case. In n dimensions use sigma_(n-1). This is standard local mathematical duality, not a claimed new theorem or physical UBT dynamics.

UBT relevance: gradient coordinates provide an explicit rank/invertibility benchmark; the dual Hessian must not be conflated with spacetime curvature or a gauge-invariant observable. The flat pullback obstruction remains intact. A separate derivation of dynamical coframe/metric, gauge invariance and independent curvature is required.

## Verification

Executed locally with SymPy 1.14.0 on 2026-12-21; 6 assertion groups passed (the following reproducer). No Lean compilation, no CI, no physical experiments, no PDF rebuild.

```python
import sympy as s
x,y,p,q,a,b,c,S=s.symbols('x y p q a b c S', real=True)
H=s.Matrix([[a,b],[b,c]])
assert s.simplify(s.trace(H.inv())-s.trace(H)/H.det())==0
D=s.Matrix([[2,1],[1,1]])
assert D.inv()!=D.applyfunc(lambda z:1/z).T
A=x**2+x*y-y**2
H=s.hessian(A,(x,y)); inv=H.inv(); X=inv*s.Matrix([p,q])
dual=s.expand(p*X[0]+q*X[1]-A.subs({x:X[0],y:X[1]}, simultaneous=True))
assert s.hessian(dual,(p,q))==inv and s.trace(inv)==0
A=x**2+x*y+2*y**2
H=s.hessian(A,(x,y)); inv=H.inv()
assert s.trace(inv)==s.trace(H)*inv.det()
u=s.symbols('u',positive=True); g=1/(4*u)
assert s.simplify(s.diff(s.sqrt(g)/g,u)/s.sqrt(g))==2
A=s.exp(x)+x; gg=1/s.diff(A,x)
assert s.simplify(s.diff(gg,x)/gg+s.diff(A,x,2)/s.diff(A,x))==0
print('6 assertion groups passed')
```

Analytical coverage 139/161 paths (114 formal draft transcripts + 25 additional triaged paths including duplicate); 22 paths remain: something-insane/014–031 and something/001–004. Do not treat triage as full transcription.
