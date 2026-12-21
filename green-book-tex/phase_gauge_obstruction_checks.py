import sympy as s
x,t=s.symbols('x t',real=True)
eta=s.diag(1,-1,-1,-1)
T=s.Matrix([t,0,0,0]); A=s.zeros(4); A[1,2]=1; A[2,1]=-1
h=s.eye(4); h[1,1]=h[2,2]=s.cos(x); h[1,2]=s.sin(x); h[2,1]=-s.sin(x)
assert s.simplify(h.T*eta*h)==eta
assert h*T==T
assert h.diff(x).subs(x,0)==A
assert A*T==s.zeros(4,1)
assert A!=s.zeros(4)
entries=s.symbols('g00 g01 g02 g03 g11 g12 g13 g22 g23 g33')
g=s.zeros(4); k=0
for i in range(4):
    for j in range(i,4):
        g[i,j]=g[j,i]=entries[k]; k+=1
J=s.diag(1,1,2,2)
sol=s.solve(list(J.T*g*J-g),entries,dict=True)[0]
assert g.subs(sol).rank()==2
for k in range(1,5):
    gens=[]
    for i in range(4):
        for j in range(i+1,4):
            B=s.zeros(4); B[i,j]=1; B[j,i]=-eta[i,i]*eta[j,j]
            if all(B[:,a]==s.zeros(4,1) for a in range(k)):gens.append(B)
    assert len(gens)==(4-k)*(3-k)//2
print('PASS: isotropy transformation, transverse metric obstruction, stabilizer dimensions')
