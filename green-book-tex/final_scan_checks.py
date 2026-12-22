import itertools
from math import comb
import sympy as s

x,y,u,v,a,b,c,d,p,q = s.symbols("x y u v a b c d p q", real=True)
J=s.Matrix([[a,b],[c,d]])
assert s.factor((J.T*J).det() - J.det()**2)==0
assert s.simplify(J.T.inv()*J.T-s.eye(2))==s.zeros(2)

X=s.Function("X")
Y=s.Function("Y")
T=s.Matrix([X(x)*Y(y),X(y)*Y(x)]).jacobian([x,y])
assert s.simplify(T.det().subs(y,x) - (X(x)**2*s.diff(Y(x),x)**2*-1+Y(x)**2*s.diff(X(x),x)**2))==0
assert s.simplify(T.det().subs({Y(x):c*X(x),Y(y):c*X(y)}).doit())==0

f=s.Function("f")(x,y)
assert s.simplify((f*s.diff(f,x,y)-s.diff(f,x)*s.diff(f,y)).subs(f,X(x)*Y(y)).doit())==0
r=s.sqrt(x*x+y*y)
P=s.Matrix([s.diff(r,x),s.diff(r,y)])
G=P*P.T
assert s.simplify(G.det())==0
assert s.simplify(G*s.Matrix([-y,x]))==s.zeros(2,1)
assert s.simplify((u*u+v*v-(P.dot(s.Matrix([u,v])))**2)-(x*v-y*u)**2/(x*x+y*y))==0
assert s.simplify(r*s.diff(r,x,y)-s.diff(r,x)*s.diff(r,y)) == -2*x*y/(x*x+y*y)

# curvature for ds^2 = da^2 + h(a)^2 db^2: K = -h''/h
R=s.symbols("R",positive=True)
alpha=s.symbols("alpha", real=True)
for h,expected in [(alpha,0),(R*s.sin(alpha/R),1/R**2),(R*s.sinh(alpha/R),-1/R**2)]:
    assert s.simplify(-s.diff(h,alpha,2)/h-expected)==0

# signature (+---), blade product sign and mask; unit coefficients only
def mul(A,B,signature):
    a,sa=A; b,sb=B
    sign=sa*sb
    for i in range(len(signature)):
        if a>>i&1:
            sign*=(-1)**((b&((1<<i)-1)).bit_count())
            if b>>i&1: sign*=signature[i]
    return a^b,sign
sig=(1,-1,-1,-1)
e=[(1|(1<<i),-1) for i in range(1,4)] # e_i e_0
one=(0,1)
for E in e: assert mul(E,E,sig)==one
for E,F in itertools.combinations(e,2):
    k,z=mul(E,F,sig); assert mul(F,E,sig)==(k,-z)
I=mul(mul(e[0],e[1],sig),e[2],sig)
assert mul(I,I,sig)==(0,-1)
assert all(mul(I,E,sig)==mul(E,I,sig) for E in e)
q=[mul((I[0],-I[1]),E,sig) for E in e]
assert all(mul(Q,Q,sig)==(0,-1) for Q in q)
assert mul(q[0],q[1],sig)==q[2]
assert mul(q[1],q[2],sig)==q[0]
assert mul(q[2],q[0],sig)==q[1]
basis=[one]+e+[mul(E,F,sig) for E,F in itertools.combinations(e,2)]+[I]
assert len({B[0] for B in basis})==8
for n in range(1,9):
    assert sum(comb(n,k) for k in range(n+1))==2**n
print("PASS: Jacobian, separability, radial projector, curvature, Clifford algebra and grade counts")
