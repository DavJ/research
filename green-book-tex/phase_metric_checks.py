import sympy as s
t, H = s.symbols('t H', real=True, nonzero=True)
eta=s.diag(1,-1,-1,-1)
theta=s.Matrix([t,0,0,0])
a=s.Function('a')(t)
E=s.diag(1,a,a,a)
q=(theta.T*eta*theta)[0]/2
dq=s.Matrix([s.diff(q,t),0,0,0])
g=E.T*eta*E
assert s.simplify((dq.T*g.inv()*dq)[0]-2*q)==0
dtheta=[theta.diff(t)]+[s.zeros(4,1)]*3
omega=[]
for mu in range(4):
    w=E[:,mu]-dtheta[mu]
    assert (theta.T*eta*w)[0]==0
    O=(w*theta.T*eta-theta*w.T*eta)/(2*q)
    assert s.simplify(O.T*eta+eta*O)==s.zeros(4)
    assert s.simplify(dtheta[mu]+O*theta-E[:,mu])==s.zeros(4,1)
    omega.append(O)
for i in range(1,4):
    # T_0i = d_t E_i + omega_0 E_i - omega_i E_0
    T=s.simplify(E[:,i].diff(t)+omega[0]*E[:,i]-omega[i]*E[:,0])
    assert T==s.eye(4)[:,i]*(a.diff(t)-a/t)
    F=s.simplify(omega[i].diff(t)+omega[0]*omega[i]-omega[i]*omega[0])
    assert s.simplify(F*theta-T)==s.zeros(4,1)
    assert s.simplify(T.subs(a,s.exp(H*t)).doit() - s.eye(4)[:,i]*s.exp(H*t)*(H-1/t))==s.zeros(4,1)
# general algebraic formula on a symbolic 2D subspace (no special frame)
x,y,u,v=s.symbols('x y u v')
B=s.diag(1,-1)
z=s.Matrix([x,y]); w=s.Matrix([y,x])*u
N=(z.T*B*z)[0]
O=(w*z.T*B-z*w.T*B)/N
assert s.simplify(O.T*B+B*O)==s.zeros(2)
assert s.simplify(O*z-w)==s.zeros(2,1)
print('PASS: eikonal, metric compatibility, reconstruction, FLRW torsion, curvature identity, algebraic lift')
