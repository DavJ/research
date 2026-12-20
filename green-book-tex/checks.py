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

# Installment 2: angular inverse and Lorentzian metric in row order (x, ct).
eta,phi=s.symbols('eta phi',real=True)
P=s.Matrix([s.tan(eta)*s.cos(phi),s.tan(eta)*s.sin(phi)])
K=P.jacobian([eta,phi])
g=K.T*s.diag(-1,1)*K
q=s.sec(eta)**2
r=s.tan(eta)
assert s.trigsimp(P.dot(P)-r*r)==0
assert s.trigsimp(K.det()-q*r)==0
correct=s.Matrix([[-q*q*s.cos(2*phi),q*r*s.sin(2*phi)],[q*r*s.sin(2*phi),r*r*s.cos(2*phi)]])
assert (g-correct).applyfunc(s.trigsimp)==s.zeros(2)
assert s.trigsimp(correct.det()+q*q*r*r)==0
print('PASS: radial identity; Jacobian determinant; angular metric pullback; metric determinant')


# Installment 3: boost and corrected inverse coordinate Jacobian.
beta,k,cp,Rp,thp,psip,wp=s.symbols('beta k cp Rp thp psip wp',real=True)
gamma=1/s.sqrt(1-beta**2)
boost=gamma*s.Matrix([[1,-beta],[-beta,1]])
invboost=gamma*s.Matrix([[1,beta],[beta,1]])
assert (boost*invboost).applyfunc(s.simplify)==s.eye(2)
assert (invboost.T*s.diag(1,-1)*invboost).applyfunc(s.simplify)==s.diag(1,-1)
T=s.Matrix([cp,Rp,thp+k*cp,psip,wp])
D=T.jacobian([cp,Rp,thp,psip,wp])
assert D==s.eye(5)+s.Matrix(5,5,lambda i,j:k if (i,j)==(2,0) else 0)
assert D.det()==1
AR,Ath,Aps=s.symbols('AR Ath Aps',real=True)
S=Rp**2*s.sin(thp+k*cp)**2
M=s.Matrix([[-1,0,0,0,A0],[0,1,0,0,AR],[0,0,Rp**2,0,Ath],[0,0,0,S,Aps],[A0,AR,Ath,Aps,G55]])
Y=s.Matrix([[-1+k*k*Rp**2,0,k*Rp**2,0,A0+k*Ath],[0,1,0,0,AR],[k*Rp**2,0,Rp**2,0,Ath],[0,0,0,S,Aps],[A0+k*Ath,AR,Ath,Aps,G55]])
assert (D.T*M*D-Y).applyfunc(s.expand)==s.zeros(5)
assert s.expand(Y.det(method='berkowitz')-M.det(method='berkowitz'))==0
print('PASS: boost inverse; boost metric invariance; rotating Jacobian; Jacobian determinant; rotating metric pullback; metric determinant')

# Installment 4: two angular shifts, constant coordinate scales, and curves.
ell,ap,bp=s.symbols('ell ap bp',real=True,nonzero=True)
rr=bp*Rp
ss=rr**2*s.sin(thp+k*ap*cp)**2
base=s.diag(-1,1,rr**2,ss)
J4=s.Matrix([[ap,0,0,0],[0,bp,0,0],[ap*k,0,1,0],[ap*ell,0,0,1]])
E=s.Matrix([[ap**2*(-1+k*k*rr**2+ell*ell*ss),0,ap*k*rr**2,ap*ell*ss],
            [0,bp**2,0,0],[ap*k*rr**2,0,rr**2,0],[ap*ell*ss,0,0,ss]])
F=s.Matrix([ap*cp,bp*Rp,thp+k*ap*cp,psip+ell*ap*cp])
assert F.jacobian([cp,Rp,thp,psip])==J4
assert (J4.T*base*J4-E).applyfunc(s.expand)==s.zeros(4)
assert s.expand(E.det(method='berkowitz')-(ap*bp)**2*base.det())==0
e=E.subs({ap:1,bp:1})
vnull=s.Matrix([1,1,-k,-ell])
vrest=s.Matrix([1,0,-k,-ell])
vshift=s.Matrix([1,0,0,0])
assert s.expand((vnull.T*e*vnull)[0])==0
assert s.expand((vrest.T*e*vrest)[0])==-1
assert s.expand((vshift.T*e*vshift)[0]-(-1+k*k*Rp**2+ell*ell*Rp**2*s.sin(thp+k*cp)**2))==0
print('PASS: scaled inverse Jacobian; angular shifts pullback; determinant; radial null curve; inertial rest curve; shifted rest curve')
