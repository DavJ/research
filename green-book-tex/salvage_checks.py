import sympy as s
x,y,z,bx,by,bz=s.symbols('x y z bx by bz', real=True)
v=s.Matrix([x,y,z]); r2=v.dot(v); D=s.diag(bx,by,bz)
B=D*v/r2**s.Rational(3,2); T=bx+by+bz; Q=(v.T*D*v)[0]
psi=(Q-T*r2/3)/(2*r2**s.Rational(3,2))
grad=lambda f:s.Matrix([s.diff(f,a) for a in v])
div=lambda F:s.simplify(sum(s.diff(F[i],v[i]) for i in range(3)))
simp=lambda F:F.applyfunc(s.simplify)
curl=lambda F:simp(s.Matrix([s.diff(F[2],y)-s.diff(F[1],z),s.diff(F[0],z)-s.diff(F[2],x),s.diff(F[1],x)-s.diff(F[0],y)]))
zero=s.zeros(3,1)
Bt=B-grad(psi)
B0=Bt-T*v/(3*r2**s.Rational(3,2))
assert div(Bt)==0
assert curl(Bt)==curl(B)
assert simp(Bt-v*(T/(3*r2**s.Rational(3,2))+3*(Q-T*r2/3)/(2*r2**s.Rational(5,2))))==zero
assert div(B0)==0 and curl(B0)==curl(B)
assert simp(curl(B)-3*s.Matrix([(by-bz)*y*z,(bz-bx)*x*z,(bx-by)*x*y])/r2**s.Rational(5,2))==zero
# Quaternion factorization: q1=q, q2=conj(q)*w/N(q)
a,b,c,d,e,f,g=s.symbols('a b c d e f g')
q=s.Quaternion(a,b,c,d); w=s.Quaternion(0,e,f,g)
N=a*a+b*b+c*c+d*d
q2=q.conjugate()*w/N
assert all(s.simplify(t)==0 for t in (q*q2-w).args)
# Coordinate flattening: A=x^2, u=x^2, x>0; covariant Laplacian unchanged.
u=s.symbols('u',positive=True)
A=u; metric=1/(4*u)
lap=s.simplify(s.diff(s.diff(A,u)/s.sqrt(metric),u)/s.sqrt(metric))
assert s.diff(A,u,2)==0 and lap==2
print('7 assertion groups passed (r>0, N(q)!=0, u>0)')
