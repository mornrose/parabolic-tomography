"""Exact identities at the dual flex, with x=1 and an irreducible cubic for s."""
from sympy import Matrix, Poly, Rational, symbols, expand, factor, rem, resultant, gcd
x,s,e,d,y=symbols("x s e d y")
P=d**3+s*d-e
D=Matrix([1,x**2,x**3,x**4])
u=x-d
A=3*u**2+s
B=u**3+s*u+e
H=Matrix([-B**2,A**2-3*u*B,B-3*u*A,A])
r=d*(3*d**2+s)*(A*x+B)

def row(poly):
    w=Poly(rem(poly,P,d),d)
    return [w.nth(i) for i in range(3)]
C=Matrix([row(v.subs(x,x+d)) for v in D]).T
for i in range(4):
    signed=(-1)**i*C[:,[j for j in range(4) if j!=i]].det()
    assert expand(signed+H[i].subs(x,x+d))==0
assert expand(rem(H.dot(D),P,d))==0
assert expand(rem(d*H.dot(D.diff(x))-r,P,d))==0
N=Matrix([row(v) for v in H[1:]]).T
V=Matrix(row(r))
F=N.det()
G=(N.adjugate()*V)[0]
assert expand(F+9*(27*e**2-24*e*x**3+4*s**3+28*s**2*x**2+52*s*x**4+16*x**6))==0
assert expand(G+3*x**2*(81*e**2-18*e*s*x+12*s**3+44*s**2*x**2+16*s*x**4))==0
print("OK, D, H and derivative. F =",factor(F),"G =",factor(G))
S=s**3+28*s**2+97*s+36
E=2*s*(s+2)/27
assert Poly(S,s).is_irreducible and all(int(S.subs(s,i))%11 for i in range(11))
def reduction(f):
    return factor(rem(f.subs({x:1,e:E}),S,s))
assert reduction(F)==reduction(G)==0
assert all(reduction(g)==0 for g in N.adjugate()*V)
K=Matrix([0,*N.adjugate()[:,2]])
J=F.diff(x)*G.diff(e)-F.diff(e)*G.diff(x)
W=Matrix.hstack(D,D.diff(x),D.diff(x,2)/2,K).det()
for label,f in [
    ("simple",F.diff(x)),("Jacobian",J),("cofactor",K[1]),
    ("osculating determinant",W),("discriminant",-4*s**3-27*e**2),
    ("distinct arguments",resultant(P,P.subs(d,d+1),d)),("product d_i",e)
]:
    assert gcd(reduction(f),S)==1
    print(label,reduction(f))
