import sympy as s
R,theta,psi,A0,A1,A2,A3,G55=s.symbols('R theta psi A0 A1 A2 A3 G55', real=True)
t,w=s.symbols('t w',real=True)
coords=s.Matrix([t,R*s.sin(theta)*s.cos(psi),R*s.sin(theta)*s.sin(psi),R*s.cos(theta),w])
J=coords.jacobian([t,R,theta,psi,w])
G=s.Matrix([[-1,0,0,0,A0],[0,1,0,0,A1],[0,0,1,0,A2],[0,0,0,1,A3],[A0,A1,A2,A3,G55]])
Ar=A1*s.sin(theta)*s.cos(psi)+A2*s.sin(theta)*s.sin(psi)+A3*s.cos(theta)
At=R*(A1*s.cos(theta)*s.cos(psi)+A2*s.cos(theta)*s.sin(psi)-A3*s.sin(theta))
Ap=R*(-A1*s.sin(theta)*s.sin(psi)+A2*s.sin(theta)*s.cos(psi))
expected=s.Matrix([[-1,0,0,0,A0],[0,1,0,0,Ar],[0,0,R**2,0,At],[0,0,0,R**2*s.sin(theta)**2,Ap],[A0,Ar,At,Ap,G55]])
assert (J.T*G*J-expected).applyfunc(s.trigsimp)==s.zeros(5)
r,h,x=s.symbols('r h x',real=True)
a,b,c=1+h*h,2*r*h*h,r*r*(h*h-1)
assert s.expand(b*b-4*a*c)==4*r*r
assert s.expand((a*x*x+b*x+c)-(x+r)*(a*x+r*(h*h-1)))==0
print('PASS: metric pullback; quadratic discriminant; polynomial factorization')
