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
