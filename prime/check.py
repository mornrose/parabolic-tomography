"""Exact symbolic checks for Tripling.md and General.md. Run with SymPy."""
from sympy import Matrix, Rational, expand, factor, cancel, symbols, simplify, sqrt, oo, limit, diff
u,v,x,y,h,a,z=symbols('u v x y h a z')
def C(t):return Matrix([1,t,t**2,t**4])
def D(t):return Matrix([1,t**2,t**3,t**4])
def det4(values):return Matrix.hstack(*values).det()
phi=(1+sqrt(5))/2
for F in (C,D):
    for start in (-2,-1):
        det=factor(det4([F(x+j) for j in range(start,start+4)]))
        print(F.__name__,start,det)
        if F is D and start==-2:
            assert simplify(det.subs(x,phi))==0 and simplify(diff(det,x).subs(x,phi))!=0
        else:assert simplify(det.subs(x,phi))!=0
f=Matrix([1,z,z*z,1/z])
H=Matrix([-3*z*z,3*z,-1,z**3])
for i in range(3):assert simplify(H.dot(f.diff(z,i)))==0
Ha=u*(u-a)*(u+1-a)
H1=u*(u+a-1)*(u-1)
r=(1+a)/3
s=(4*a-a*a-1)/3
b=(5*a-1)/(1+4*a)
d=2*a*(1-2*a)/(1+a)
for H in (Ha,H1):assert simplify(sum(expand(H).coeff(u,j)*c for j,c in enumerate((0,1,r,s))))==0
B=Ha+d*H1
assert simplify(B-(1+d)*u*(u+a)*(u-b))==0
assert simplify((a*diff(Ha,u)+d*diff(H1,u)).subs(u,0)-(1-a)*(d-a*a))==0
K=1+1/(1-a)+(1+4*a)/(9*a)
L=3*(1+a)/(4*a-a*a-1)
assert simplify((diff(B,u)/B).subs(u,-1)+K)==0
assert simplify(3*r/s-L)==0
for F,G,c in ((C,D,1),(D,C,3)):
    expr=expand((u-v)**3*(c*u+(4-c)*v))
    M=Matrix(4,4,lambda i,j:expr.coeff(u,F(u)[i].as_poly(u).degree()).coeff(v,G(v)[j].as_poly(v).degree()))
    assert M.det()!=0
    assert expand((F(u).T*M*G(v))[0]-expr)==0
    for j in range(3):assert simplify((F(u).T*M*G(v).diff(v,j))[0].subs(v,u))==0
    E=Matrix.hstack(*(F(y+h*u).diff(u,j).subs(u,0)/[1,1,2,6][j] for j in range(4)))
    T=(1,u,u**2,u**3)
    assert [limit(t,y,oo) for t in (E.inv()*F(y+h*u))]==list(T)
    w=(E*Matrix([0,1,r,s])).T*M*G(y+h*v)
    assert simplify(limit((w[0].diff(v)/w[0]).subs(v,0),y,oo)+L)==0
    print(F.__name__,G.__name__,'pairing',M)
print('PASS')
