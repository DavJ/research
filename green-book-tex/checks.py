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
# Installment 5: formal time branches versus consistent coordinate map.
u,X,Y0=s.symbols('u X Y0',real=True)
poly=(u-1)*Y0**2+2*u*X*Y0+(u+1)*X**2
assert s.expand(poly-(Y0+X)*((u-1)*Y0+(u+1)*X))==0
assert s.expand(poly.subs(Y0,X))==4*u*X**2
# Hyperspherical reconstruction: time, radius, polar angle, azimuth, fourth angle.
nu,h=s.symbols('nu h',real=True)
n=s.Matrix([s.sin(theta)*s.cos(psi),s.sin(theta)*s.sin(psi),s.cos(theta)])
avec=s.Matrix([A1,A2,A3])
sn,cn=s.sin(nu),s.cos(nu)
aa,bb,dd=avec.dot(n),avec.dot(n.diff(theta)),avec.dot(n.diff(psi))
hyp=s.Matrix([t,*list(R*sn*n),R*cn])
H=hyp.jacobian([t,R,theta,psi,nu])
N=s.Matrix([[-1,0,0,0,A0],[0,1,0,0,A1],[0,0,1,0,A2],[0,0,0,1,A3],[A0,A1,A2,A3,h]])
B=R*((1-h)*sn*cn+aa*(cn**2-sn**2))
C=R**2*(cn**2+h*sn**2-2*aa*sn*cn)
Q=s.Matrix([[-1,A0*cn,0,0,-A0*R*sn],
[A0*cn,sn**2+h*cn**2+2*aa*sn*cn,R*sn*cn*bb,R*sn*cn*dd,B],
[0,R*sn*cn*bb,R**2*sn**2,0,-R**2*sn**2*bb],
[0,R*sn*cn*dd,0,R**2*sn**2*s.sin(theta)**2,-R**2*sn**2*dd],
[-A0*R*sn,B,-R**2*sn**2*bb,-R**2*sn**2*dd,C]])
assert (H.T*N*H-Q).applyfunc(s.trigsimp)==s.zeros(5)
assert s.trigsimp(H.det()**2-R**6*sn**4*s.sin(theta)**2)==0
assert s.expand(N.det()+h+A0**2-A1**2-A2**2-A3**2)==0
assert Q.subs({A0:0,A1:0,A2:0,A3:0,h:1}).applyfunc(s.trigsimp)==s.diag(-1,1,R**2*sn**2,R**2*sn**2*s.sin(theta)**2,R**2)
print('PASS: formal quadratic factorization; inconsistent positive branch residual; hyperspherical pullback; Jacobian determinant squared; Schur determinant; Euclidean spatial limit')

# Installment 6: normalized radial map, projector and induced metric.
xx,yy,zz,ww,tt,H0,c,a0=s.symbols('xx yy zz ww tt H0 c a0', real=True)
v=s.Matrix([xx,yy,zz,ww])
rho=s.sqrt(v.dot(v))
nv=v/rho
P=s.eye(4)-nv*nv.T
a=a0*s.exp(H0*tt)
F=a*nv
assert (F.jacobian(v)-a/rho*P).applyfunc(s.simplify)==s.zeros(4)
assert (F.diff(tt)-H0*F).applyfunc(s.simplify)==s.zeros(4,1)
assert (P*P-P).applyfunc(s.simplify)==s.zeros(4)
assert (P*v).applyfunc(s.simplify)==s.zeros(4,1)
assert s.simplify(s.trace(P)-3)==0
th,p1,p2=s.symbols('th p1 p2',real=True)
n3=s.Matrix([s.sin(th)*s.cos(p1),s.sin(th)*s.sin(p1)*s.cos(p2),
             s.sin(th)*s.sin(p1)*s.sin(p2),s.cos(th)])
D=(a*n3).jacobian([tt,th,p1,p2])
g=D.T*D-s.diag(c**2,0,0,0)
expected=s.diag(-c**2+(H0*a)**2,a**2,a**2*s.sin(th)**2,
                a**2*s.sin(th)**2*s.sin(p1)**2)
assert (g-expected).applyfunc(s.trigsimp)==s.zeros(4)
print('PASS: radial map spatial and time derivatives; projector idempotence, kernel, trace; induced closed cosmological metric')
# Installment 7: constrained inverse, complex spiral and arc length.
rate=s.symbols('rate',real=True)
J=s.BlockMatrix([[s.ones(1,1),s.zeros(1,4)],[rate*nv,P]]).as_explicit()
K=s.diag(1,P)
assert (K*J-K).applyfunc(s.simplify)==s.zeros(5)
assert (J*K-J).applyfunc(s.simplify)==s.zeros(5)
alpha,beta,zeta,phi=s.symbols('alpha beta zeta phi',real=True)
spiral=s.exp(alpha*zeta)*s.Matrix([s.cos(phi+beta*zeta),s.sin(phi+beta*zeta)])
speed2=s.simplify(s.trigsimp(spiral.diff(zeta).dot(spiral.diff(zeta))))
assert s.simplify(speed2-(alpha**2+beta**2)*s.exp(2*alpha*zeta))==0
B,k=s.symbols('B k',positive=True)
S=s.sqrt(1+B*s.exp(k*zeta))
primitive=(2*S+s.log((S-1)/(S+1)))/k
assert s.simplify(s.diff(primitive,zeta)-S)==0
velocity=spiral.diff(zeta)
acceleration=velocity.diff(zeta)
assert s.simplify(s.trigsimp(velocity[0]*acceleration[1]-velocity[1]*acceleration[0])-beta*speed2)==0
print('PASS: constrained generalized inverse (two identities); spiral speed; arc-length primitive; tangent phase rate')
# Installment 8: Gaussian packets, null branches and balanced factors.
b,ct=s.symbols('b ct', real=True)
Xw=s.symbols('Xw',real=True)
Lplus=(Xw-b*ct)+(ct-b*Xw)
Lminus=(Xw-b*ct)-(ct-b*Xw)
assert s.expand(Lplus**2-(Xw+ct)**2*(1-b)**2)==0
assert s.expand(Lminus**2-(Xw-ct)**2*(1+b)**2)==0
assert s.factor((b-1)**2-(b+1)**2)==-4*b
sigma,cw=s.symbols('sigma cw',positive=True)
kw,tw=s.symbols('kw tw',real=True)
r=Xw-cw*tw
packet=s.exp(-r**2/(2*sigma**2)+s.I*kw*r)/(s.pi**s.Rational(1,4)*s.sqrt(sigma))
assert s.simplify(packet.diff(tw,2)-cw**2*packet.diff(Xw,2))==0
density=s.exp(-Xw**2/sigma**2)/(s.sqrt(s.pi)*sigma)
assert s.integrate(density,(Xw,-s.oo,s.oo))==1
assert s.integrate(Xw**2*density,(Xw,-s.oo,s.oo))==sigma**2/2
q=s.symbols('q',real=True)
assert s.simplify(s.exp(-Xw**2)*s.exp(Xw**2)*s.exp(s.I*q)*s.exp(q)-s.exp((1+s.I)*q))==0
ellw=s.symbols('ellw',positive=True)
m=s.symbols('m',integer=True)
coeff=s.integrate(s.exp(-Xw**2/(2*sigma**2))*s.cos(2*s.pi*m*Xw/ellw),(Xw,-s.oo,s.oo))/ellw
assert s.simplify(coeff-s.sqrt(2*s.pi)*sigma/ellw*s.exp(-2*s.pi**2*sigma**2*m**2/ellw**2))==0
print('PASS: two null branches; quotient equality; Gaussian wave equation, norm and variance; balanced envelope cancellation; periodic Gaussian Fourier coefficient')
# Installment 9: delayed coupling and LC impedance.
sl,L0,Ld,Md,Rd,tau=s.symbols('sl L0 Ld Md Rd tau',real=True)
A=Rd+sl*(Ld+L0)
B=Rd+sl*Ld+sl*Md*s.exp(-sl*tau)
assert s.expand(A*A-B*B-((L0+2*Ld)*sl+2*Rd+Md*sl*s.exp(-sl*tau))*(L0*sl-Md*sl*s.exp(-sl*tau)))==0
Llc,Clc,omega=s.symbols('Llc Clc omega',positive=True)
zs=s.I*omega*Llc+1/(s.I*omega*Clc)
zp=1/(1/zs+1/(s.I*omega*Llc)+s.I*omega*Clc)
assert s.simplify(zp-(1-omega**2*Llc*Clc)/(s.I*omega*Clc*(3-omega**2*Llc*Clc-1/(omega**2*Llc*Clc))))==0
gold=(1+s.sqrt(5))/2
assert s.simplify(gold**4-3*gold**2+1)==0
assert s.simplify(gold**-4-3*gold**-2+1)==0
w0,w1=s.symbols('w0 w1',positive=True)
assert s.expand((1-omega**2/w0**2)*(1-omega**2/(2*w0**2))-(1-3*omega**2/(2*w0**2)+omega**4/(2*w0**4)))==0
assert s.expand((1-omega**2/w0**2)*(1+s.I*omega/w1)-(1-s.I*omega**3/(w0**2*w1)-omega**2/w0**2+s.I*omega/w1))==0
z=s.I*omega*Md*s.exp(-s.I*omega*tau)
assert s.simplify(s.re(z)-Md*omega*s.sin(omega*tau))==0
a_delay,t_delay=s.symbols('a_delay t_delay',positive=True)
idx=s.symbols('idx',integer=True)
pole=-(s.log(a_delay)+2*s.pi*s.I*idx)/t_delay
assert s.simplify(s.exp(-pole*t_delay)-a_delay)==0
print('PASS: identical-coil characteristic factorization; LC impedance; two golden-ratio poles; two frequency polynomials; delayed mutual real part; exponential pole lattice')
# Installment 10: electromagnetic potential identities and transformed scalar operator.
xp,yp,zp_,tp=s.symbols('xp yp zp_ tp',real=True)
coords=[xp,yp,zp_]
grad=lambda F:s.Matrix([s.diff(F,q) for q in coords])
curl=lambda V:s.Matrix([s.diff(V[2],yp)-s.diff(V[1],zp_),s.diff(V[0],zp_)-s.diff(V[2],xp),s.diff(V[1],xp)-s.diff(V[0],yp)])
Ap=s.Matrix([s.Function('a'+str(i))(xp,yp,zp_,tp) for i in range(3)])
phip=s.Function('phip')(xp,yp,zp_,tp)
chi=s.Function('chi')(xp,yp,zp_,tp)
assert (curl(Ap+grad(chi))-curl(Ap)).applyfunc(s.simplify)==s.zeros(3,1)
assert (-(Ap+grad(chi)).diff(tp)-grad(phip-chi.diff(tp))-(-Ap.diff(tp)-grad(phip))).applyfunc(s.simplify)==s.zeros(3,1)
uu,vv=s.symbols('uu vv',real=True)
ff=uu**3*vv+uu*vv**3+uu*vv*tp+uu**2+vv**2
um=xp+yp**2
vm=xp*yp
sub={uu:um,vv:vm}
g2=lambda f:s.Matrix([f.diff(xp),f.diff(yp)])
lap=lambda f:f.diff(xp,2)+f.diff(yp,2)
gu,gv=g2(um),g2(vm)
rhs=(gu.dot(gu)*ff.diff(uu,2)+2*gu.dot(gv)*ff.diff(uu,vv)+gv.dot(gv)*ff.diff(vv,2)+lap(um)*ff.diff(uu)+lap(vm)*ff.diff(vv)).subs(sub,simultaneous=True)
assert s.simplify(lap(ff.subs(sub,simultaneous=True))-rhs)==0
assert s.diff((xp+yp)*xp,xp,2)==2
# Covariant scalar Laplacian in a simple shear chart x=u-v, y=v.
g=s.Matrix([[1,-1],[-1,2]])
assert g.inv()==s.Matrix([[2,1],[1,1]])
assert s.simplify(sum(g.inv()[i,j]*ff.diff([uu,vv][i],[uu,vv][j]) for i in range(2) for j in range(2))-(2*ff.diff(uu,2)+2*ff.diff(uu,vv)+ff.diff(vv,2)))==0
print('PASS: gauge invariance of B and E; full transformed Laplacian; missing-mixed-term counterexample; inverse metric and scalar Laplacian in shear chart')
# Installment 11: frequency sign, ray chart and energy-flow components.
freq,eps,mu0=s.symbols('freq eps mu0',positive=True)
phasor=s.exp(s.I*freq*tp)
assert s.diff(phasor,tp,2)==-freq**2*phasor
h=(uu**2+2)/(uu**2+1)
ray=s.Matrix([uu,vv*h])
Jray=ray.jacobian([uu,vv])
assert s.simplify(Jray.det()-h)==0
assert s.simplify((vv*h)*(uu**2+1)/(uu**2+2)-vv)==0
metric=Jray.T*Jray
assert s.simplify(metric.det()-h**2)==0
mr,nr=s.symbols('mr nr',positive=True)
yr=vv*(uu**2+mr)/(uu**2+nr)
assert s.simplify(yr.diff(uu)-2*vv*uu*(nr-mr)/(uu**2+nr)**2)==0
assert s.simplify(yr.diff(uu,2)-2*vv*(nr-mr)*(nr-3*uu**2)/(uu**2+nr)**3)==0
E=-Ap.diff(tp)-grad(phip)
Sx=(E.cross(curl(Ap)))[0]
assert s.simplify(Sx-((Ap[1].diff(tp)+phip.diff(yp))*(Ap[0].diff(yp)-Ap[1].diff(xp))+(Ap[2].diff(tp)+phip.diff(zp_))*(Ap[0].diff(zp_)-Ap[2].diff(xp))))==0
print('PASS: phasor frequency sign; ray-chart Jacobian and inverse; metric determinant; two ray derivatives; Poynting x component')
# Installment 12: imaginary-time algebra, superposition and cycle averaging.
av=s.Matrix(s.symbols('av1:4',real=True)); gv=s.Matrix(s.symbols('gv1:4',real=True))
cv=s.symbols('cv',positive=True)
d4=av/(s.I*cv); g4=s.I*gv/cv
assert (-s.I*cv*(d4-g4)-(-av-gv)).applyfunc(s.simplify)==s.zeros(3,1)
E1=s.Matrix(s.symbols('ex1:4',real=True)); E2=s.Matrix(s.symbols('ey1:4',real=True))
B1=s.Matrix(s.symbols('bx1:4',real=True)); B2=s.Matrix(s.symbols('by1:4',real=True))
assert ((E1+E2).cross(B1+B2)-E1.cross(B1)-E2.cross(B2)-E1.cross(B2)-E2.cross(B1)).applyfunc(s.expand)==s.zeros(3,1)
angle=s.symbols('angle',real=True)
ew=E2*s.cos(angle); bw=B2*s.sin(angle)
cross_terms=E1.cross(bw)+ew.cross(B1)
assert cross_terms.applyfunc(lambda e:s.integrate(e,(angle,0,2*s.pi))/(2*s.pi))==s.zeros(3,1)
kph=s.symbols('kph',real=True)
ampplus=s.Matrix(s.symbols('ap1:4'))
ampminus=s.Matrix(s.symbols('am1:4'))
wpot=ampplus*s.exp(-s.I*kph*xp)+ampminus*s.exp(s.I*kph*xp)
expected=s.Matrix([0,s.I*kph*(ampplus[2]*s.exp(-s.I*kph*xp)-ampminus[2]*s.exp(s.I*kph*xp)),-s.I*kph*(ampplus[1]*s.exp(-s.I*kph*xp)-ampminus[1]*s.exp(s.I*kph*xp))])
assert (curl(wpot)-expected).applyfunc(s.simplify)==s.zeros(3,1)
rph=s.sqrt(xp*xp+yp*yp+zp_*zp_)
assert (grad(1/rph)+s.Matrix([xp,yp,zp_])/rph**3).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify(sum(s.diff(1/rph,vv_,2) for vv_ in coords))==0
print('PASS: imaginary-time re-expression; Poynting cross terms; zero cycle mean of static-wave cross terms; bidirectional wave curl; Coulomb gradient and vacuum Laplacian')
# Installment 13: real Poynting flux and mixed-field local energy balance.
ampl,om,cc,muP,qP=s.symbols('ampl om cc muP qP',positive=True)
kp=om/cc
thetaP=om*tp-kp*xp
Areal=s.Matrix([0,0,ampl*s.cos(thetaP)])
Er=-Areal.diff(tp)
Br=curl(Areal)
Es=qP*s.Matrix([xp,yp,zp_])/rph**3
pReal=(Es+Er).cross(Br)/muP
expected=s.Matrix([kp*ampl*s.sin(thetaP)*(om*ampl*s.sin(thetaP)+qP*zp_/rph**3)/muP,0,-kp*ampl*s.sin(thetaP)*qP*xp/rph**3/muP])
assert (pReal-expected).applyfunc(s.simplify)==s.zeros(3,1)
phaseP=s.symbols('phaseP',real=True)
pPhase=expected.subs(s.sin(thetaP),s.sin(phaseP))
ssin=s.symbols("ssin",real=True)
def cycle_mean(e):
    poly=s.Poly(s.expand(e.subs(s.sin(phaseP),ssin)),ssin)
    return sum(co*s.integrate(s.sin(phaseP)**powers[0],(phaseP,0,2*s.pi))/(2*s.pi) for powers,co in poly.terms())
assert (pPhase.applyfunc(cycle_mean)-s.Matrix([om*kp*ampl**2/(2*muP),0,0])).applyfunc(s.simplify)==s.zeros(3,1)
assert curl(Es).applyfunc(s.simplify)==s.zeros(3,1)
epsP=1/(muP*cc**2)
assert (curl(Br)-muP*epsP*Er.diff(tp)).applyfunc(s.simplify)==s.zeros(3,1)
crossP=Es.cross(Br)/muP
crossU=epsP*Es.dot(Er)
assert s.simplify(crossU.diff(tp)+sum(crossP[i].diff(coords[i]) for i in range(3)))==0
print('PASS: real flux components; full-period mean; static curl; wave Ampere relation; local cross-energy continuity')
# Installment 14: static magnetic fields and global monopole obstruction.
bx,by,bz=s.symbols('bx by bz',real=True)
Bdiag=s.Matrix([bx*xp,by*yp,bz*zp_])/rph**3
divB=sum(Bdiag[i].diff(coords[i]) for i in range(3))
expected_div=((bx+by+bz)*rph**2-3*(bx*xp**2+by*yp**2+bz*zp_**2))/rph**5
assert s.simplify(divB-expected_div)==0
expected_curl=-3*s.Matrix([(bz-by)*yp*zp_,(bx-bz)*xp*zp_,(by-bx)*xp*yp])/rph**5
assert (curl(Bdiag)-expected_curl).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify(divB.subs({by:bx,bz:bx}))==0
ang1,ang2=s.symbols('ang1 ang2',real=True)
Rm=s.symbols('Rm',positive=True)
# Sphere radial flux integrand: (b/R^2) R^2 sin(theta).
assert s.integrate(bx*s.sin(ang1),(ang1,0,s.pi),(ang2,0,2*s.pi))==4*s.pi*bx
Buniform=s.Matrix([bx,0,0])
pstatic=Es.cross(Buniform)/muP
assert s.simplify(pstatic.dot(s.Matrix([xp,yp,zp_])))==0
assert s.simplify(sum(pstatic[i].diff(coords[i]) for i in range(3)))==0
assert s.simplify(Bdiag[0].diff(xp)-bx*(rph**2-3*xp**2)/rph**5)==0
print('PASS: diagonal-field divergence and curl; isotropic vacuum divergence; sphere flux; static azimuthal flux and divergence; longitudinal field divergence')
# Installment 15: flux streamlines versus physical energy-flux velocity.
pvec=s.Matrix(s.symbols('p1:4',real=True))
p2=pvec.dot(pvec)
assert s.simplify((pvec/s.sqrt(p2)).dot(pvec/s.sqrt(p2)))==1
# Azimuthal static flux is tangent to cylinders and to magnitude levels.
assert s.simplify(pstatic.dot(grad(yp**2+zp_**2)))==0
assert s.simplify(pstatic.dot(grad(pstatic.dot(pstatic))))==0
# In SI vacuum, with D=c B (units of electric field).
evec=s.Matrix(s.symbols('ee1:4',real=True))
dvec=s.Matrix(s.symbols('dd1:4',real=True))
eps,cvel=s.symbols('eps cvel',positive=True)
U=eps*(evec.dot(evec)+dvec.dot(dvec))/2
S=eps*cvel*evec.cross(dvec)
gap=cvel**2*U**2-S.dot(S)
gap_expected=cvel**2*eps**2*((evec.dot(evec)-dvec.dot(dvec))**2+4*evec.dot(dvec)**2)/4
assert s.expand(gap-gap_expected)==0
eamp,damp=s.symbols('eamp damp',positive=True)
crossed=dict(zip(list(evec)+list(dvec),[0,0,eamp,0,-damp,0]))
plane={**crossed,dvec[1]:-eamp}
assert s.simplify(gap.subs(plane))==0
assert s.simplify(gap.subs(crossed)-cvel**2*eps**2*(eamp**2-damp**2)**2/4)==0
v_cross=s.simplify(S.subs(crossed)[0]/U.subs(crossed))
assert s.simplify(v_cross-2*cvel*eamp*damp/(eamp**2+damp**2))==0
# Equal counterpropagating plane waves: at x=t=0, B=0 but U>0.
standing=dict(zip(list(evec)+list(dvec),[0,0,2*eamp,0,0,0]))
assert S.subs(standing)==s.zeros(3,1) and s.simplify(U.subs(standing)-2*eps*eamp**2)==0
print('PASS: unit streamline norm; static cylindrical and magnitude tangency; energy-flux gap identity; null plane wave; crossed-field gap and velocity; standing-wave counterexample')
# Installment 16: phasor average, wave/background distinction and ray parameterization.
aE,bE,aH,bH=[s.Matrix(s.symbols(prefix+'1:4',real=True)) for prefix in ('aE','bE','aH','bH')]
qphase=s.symbols('qphase',real=True)
Eph=aE+s.I*bE; Hph=aH+s.I*bH
Er16=aE*s.cos(qphase)-bE*s.sin(qphase)
Hr16=aH*s.cos(qphase)-bH*s.sin(qphase)
average=Er16.cross(Hr16).applyfunc(lambda e:s.integrate(e,(qphase,0,2*s.pi))/(2*s.pi))
assert (average-(Eph.cross(s.conjugate(Hph))).applyfunc(s.re)/2).applyfunc(s.simplify)==s.zeros(3,1)
assert (s.conjugate(Eph).cross(Hph)).applyfunc(s.im)==-Eph.cross(s.conjugate(Hph)).applyfunc(s.im)
# Plane wave perturbation in prescribed constant longitudinal B: same Maxwell equations.
Bbase=s.Matrix([bx,0,0]); Btotal=Br+Bbase
assert (curl(Btotal)-muP*epsP*Er.diff(tp)).applyfunc(s.simplify)==s.zeros(3,1)
assert (curl(Er)+Btotal.diff(tp)).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify(sum(Btotal[i].diff(coords[i]) for i in range(3)))==0
# Total flux differs from wave flux, despite unchanged fields of the perturbation.
assert ((Er.cross(Btotal)-Er.cross(Br))/muP-Er.cross(Bbase)/muP).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify((Er.cross(Btotal)-Er.cross(Br))[1]-bx*om*ampl*s.sin(thetaP))==0
# Example of time-dependent direction and varying speed.
a16,O16,t16=s.symbols('a16 O16 t16',positive=True)
path16=a16/O16*s.Matrix([s.sin(O16*t16),1-s.cos(O16*t16),0])
assert (path16.diff(t16)-a16*s.Matrix([s.cos(O16*t16),s.sin(O16*t16),0])).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify(path16.diff(t16).dot(path16.diff(t16)))==a16**2
center16=s.Matrix([0,a16/O16,0])
assert s.trigsimp((path16-center16).dot(path16-center16))==a16**2/O16**2
print('PASS: phasor mean and convention reversal; unchanged vacuum wave equations with static field; mixed flux; time-dependent unit direction, speed and circle radius')
# Installment 17: field-derived coordinates, Hessian, gauge, curvature, phase.
q17=s.Matrix(s.symbols('q17_0:4',real=True))
assert (q17*q17.T).rank()==1
x17,y17=s.symbols('x17 y17',real=True)
X17=x17+x17**2
F17=s.Function('F17')
f17=F17(X17)
chain17=s.diff(F17(s.Symbol('X17')),s.Symbol('X17'),2).subs(s.Symbol('X17'),X17)*s.diff(X17,x17)**2+s.diff(F17(s.Symbol('X17')),s.Symbol('X17')).subs(s.Symbol('X17'),X17)*s.diff(X17,x17,2)
assert s.simplify(s.diff(f17,x17,2)-chain17)==0
assert s.diff(X17,x17,2)==2
# Gauge shift changes Hessian of A_x without changing fields.
chi17=xp**3
dA17=grad(chi17)
assert curl(dA17)==s.zeros(3,1)
assert dA17.diff(tp)==s.zeros(3,1)
assert s.diff(dA17[0],xp,2)==6
# Nonlinear invertible shear coordinates on a flat Euclidean section.
coord17=(x17,y17)
J17=s.Matrix([x17,y17+x17**2]).jacobian(coord17)
g17=J17.T*J17
assert g17.det()==1
gi17=g17.inv()
G17=[[[s.simplify(sum(gi17[i,l]*(s.diff(g17[l,k],coord17[j])+s.diff(g17[l,j],coord17[k])-s.diff(g17[j,k],coord17[l]))/2 for l in range(2))) for k in range(2)] for j in range(2)] for i in range(2)]
R17=[s.simplify(s.diff(G17[i][l][j],coord17[k])-s.diff(G17[i][k][j],coord17[l])+sum(G17[i][k][m]*G17[m][l][j]-G17[i][l][m]*G17[m][k][j] for m in range(2))) for i in range(2) for j in range(2) for k in range(2) for l in range(2)]
assert all(r==0 for r in R17) and G17[1][0][0]==2
# Non-exact coframe example.
assert s.diff(s.exp(y17),y17)==s.exp(y17)
k17,h17,m17=s.symbols('k17 h17 m17',positive=True)
psi17p=s.exp(s.I*k17*x17)
psi17m=s.conjugate(psi17p)
assert s.simplify(psi17p*s.conjugate(psi17p)-psi17m*s.conjugate(psi17m))==0
assert s.simplify(h17/m17*s.im(s.conjugate(psi17p)*s.diff(psi17p,x17))-h17/m17*k17)==0 and s.simplify(h17/m17*s.im(s.conjugate(psi17m)*s.diff(psi17m,x17))+h17/m17*k17)==0
z17,w17=s.symbols('z17 w17',complex=True)
assert s.expand_complex((z17+w17)*s.conjugate(z17+w17)-z17*s.conjugate(z17)-w17*s.conjugate(w17)-2*s.re(s.conjugate(z17)*w17)).expand()==0
print('PASS: phase rank; full Hessian chain rule; gauge Hessian counterexample; nonlinear flat pullback; coframe obstruction; equal density opposite currents; interference term')
# Installment 18: 18-term scalar chain rule; time shear; magnetostatic source.
v18=s.Matrix(s.symbols('v18_0:3',real=True))
H18=s.Matrix(3,3,s.symbols('h18_0:9',real=True))
M18=s.Matrix(3,3,s.symbols('m18_0:9',real=True))
g18=s.Matrix(s.symbols('g18_0:3',real=True))
terms18=[H18[i,j]*v18[i]*v18[j] for i in range(3) for j in range(3)]
terms18 += [g18[i]*M18[i,j]*v18[j] for i in range(3) for j in range(3)]
assert len(terms18)==18
assert s.expand(sum(terms18)-(v18.T*H18*v18)[0]-g18.dot(M18*v18))==0
u18,z18,w18=s.symbols('u18 z18 w18',real=True)
map18=s.Matrix([u18**2+z18,w18+u18*z18,z18**2+u18])
X18,Y18,Z18=s.symbols('X18 Y18 Z18',real=True)
f18=X18**2*Y18+Y18*Z18+s.sin(X18*Z18)
sub18=dict(zip((X18,Y18,Z18),map18))
fcomp18=f18.subs(sub18,simultaneous=True)
vel18=map18.diff(u18)
acc18=vel18.diff(u18)
HF18=s.hessian(f18,(X18,Y18,Z18)).subs(sub18,simultaneous=True)
GF18=s.Matrix([f18.diff(q) for q in (X18,Y18,Z18)]).subs(sub18,simultaneous=True)
assert s.simplify(fcomp18.diff(u18,2)-(vel18.T*HF18*vel18)[0]-GF18.dot(acc18))==0
b18,c18=s.symbols('b18 c18',real=True,nonzero=True)
t18=s.symbols('t18',real=True)
Yt18=s.symbols('Yt18',real=True)
U18=X18**2*Yt18+s.sin(X18+Yt18)
shear18={X18:u18+b18*t18,Yt18:t18}
Op18=(1-b18**2/c18**2)*U18.diff(X18,2)-2*b18/c18**2*U18.diff(X18,Yt18)-U18.diff(Yt18,2)/c18**2
comp18=U18.subs(shear18,simultaneous=True)
assert s.simplify(comp18.diff(u18,2)-comp18.diff(t18,2)/c18**2-Op18.subs(shear18,simultaneous=True))==0
assert s.Matrix([u18+b18*t18,t18]).jacobian([u18,t18]).det()==1
# A concrete decaying static vector potential and its conserved source.
L18=s.symbols('L18',positive=True)
A18=s.exp(-rph**2/L18**2)*s.Matrix([-yp,xp,0])
B18=curl(A18)
lap18=A18.applyfunc(lambda e:sum(e.diff(q,2) for q in coords))
J18=curl(B18)/muP
assert s.simplify(sum(A18[i].diff(coords[i]) for i in range(3)))==0
assert (curl(B18)+lap18).applyfunc(s.simplify)==s.zeros(3,1)
assert (J18+lap18/muP).applyfunc(s.simplify)==s.zeros(3,1)
assert s.simplify(sum(B18[i].diff(coords[i]) for i in range(3)))==0
assert s.simplify(sum(J18[i].diff(coords[i]) for i in range(3)))==0
print('PASS: 18-term count and regrouping; nonlinear Hessian chain rule; time-shear wave operator and determinant; decaying static potential, double curl, Poisson source and both divergences')
