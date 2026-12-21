"""Exact checks for the historical Maxima Lorentz-to-biquaternion system."""
import sympy as s
a,b,c,d, f = s.symbols("a b c d f", real=True)
M=s.Matrix([[a,d],[d,a]])
assert M.det() == a*a-d*d
assert s.expand(a*(a*c+b*d)-d*(d*c+b*a)) == s.expand(c*(a*a-d*d))
assert s.expand(a*(d*c+b*a)-d*(a*c+b*d)) == s.expand(b*(a*a-d*d))
# Parametrize the two signs by a common sign (the checks are quadratic).
u=s.symbols("u", real=True)
av=1/s.sqrt(1-u*u)
dv=u*av
beta=2*u/(1+u*u)
gamma=(1+u*u)/(1-u*u)
for expr in [b*b-c*c,a*a-d*d-1,b*c-a*d+f,a*c+b*d,d*c+b*a]:
    assert s.simplify(expr.subs({a:av,b:0,c:0,d:dv,f:beta*gamma/2}))==0
# Original Hamilton matrix convention, arbitrary boost direction.
x,y,z=s.symbols("dx dy dz", real=True)
v=s.Matrix([x,y,z])
E=s.eye(2)
I=s.diag(s.I,-s.I)
J=s.Matrix([[0,1],[-1,0]])
K=s.Matrix([[0,s.I],[s.I,0]])
H=[E,s.I*I,s.I*J,s.I*K]
g=a*E+x*H[1]+y*H[2]+z*H[3]
gqc=a*E-x*H[1]-y*H[2]-z*H[3]
gcc=gqc
n=a*a-v.dot(v)
assert (g*gqc-n*E).applyfunc(s.expand)==s.zeros(2)
assert g.det().expand()==n.expand()
assert gqc.H==gcc
L=s.Matrix(4,4,lambda i,j:s.expand(s.trace(H[i]*gqc*H[j]*gcc)/2))
target=s.zeros(4)
target[0,0]=a*a+v.dot(v)
target[0,1:4]=-2*a*v.T
target[1:4,0]=-2*a*v
target[1:4,1:4]=n*s.eye(3)+2*v*v.T
assert (L-target).applyfunc(s.expand)==s.zeros(4)
eta=s.diag(1,-1,-1,-1)
assert (L.T*eta*L-n*n*eta).applyfunc(s.expand)==s.zeros(4)
# Show equality to the usual rational rapidity chart, all three directions.
p,q,r=s.symbols("p q r", real=True)
w=s.Matrix([p,q,r])
rho=w.dot(w)
av=1/s.sqrt(1-rho)
lv=L.subs({a:av,x:av*p,y:av*q,z:av*r}).applyfunc(s.simplify)
expected=s.eye(4)
expected[0,0]=(1+rho)/(1-rho)
expected[0,1:4]=-2*w.T/(1-rho)
expected[1:4,0]=-2*w/(1-rho)
expected[1:4,1:4]=s.eye(3)+2*w*w.T/(1-rho)
assert (lv-expected).applyfunc(s.simplify)==s.zeros(4)
print("All exact checks passed: five reduced equations, 3D boost, norm, metric, rapidity chart.")
phi=(1+s.sqrt(5))/2
assert s.simplify((s.sqrt(5)+1)/2-phi)==0
assert s.simplify((s.sqrt(5)-1)/2-1/phi)==0
assert s.simplify((2/s.sqrt(5))*s.sqrt(5)/2-1)==0
print("Golden-ratio special point checked (not a quantization condition).")
