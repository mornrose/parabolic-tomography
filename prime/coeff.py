"""Independent symbolic checks for Tripling.md, with fixed dual coordinates."""
import sympy as sp
from itertools import combinations
x, y, u, d, l, Y = sp.symbols("x y u d l Y")
def C(z):
    return sp.Matrix([1, z, z**2, z**4])
def D(z):
    return sp.Matrix([-3*z**4, 8*z**3, -6*z**2, 1])
def check(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)
def elem(xs, k):
    return sum(sp.prod(c) for c in combinations(xs,k))
def vand(xs):
    return sp.prod(b-a for a,b in combinations(xs,2))
def dual(v):
    rows=sp.Matrix.hstack(v, v.diff(Y), v.diff(Y,2)/2)
    return sp.Matrix([(-1)**k * rows[[i for i in range(4) if i!=k],:].det() for k in range(4)])
def det(F,xs):
    return sp.Matrix.hstack(*(F(z) for z in xs)).det()
check(D(x).dot(C(y)) - (y-x)**3*(y+3*x))
T = sp.Matrix([Y,Y**2,Y**3,1])
Tstar = sp.Matrix([3*Y**2,-3*Y,1,-Y**3])
for v,w in ((T,Tstar),(Tstar,T)):
    R=dual(v)
    c=R[0]/w[0]
    check(c.diff(Y))
    assert sp.simplify(c) != 0
    for r in R-c*w:
        check(r)
print('dual cubic and return checked')
a,b,c,e=sp.symbols('a b c e')
for F,G,ell,scalar in ((C,D,1,1),(D,C,3,144)):
    xs=(a,b,c,e)
    check(det(F,xs)-scalar*vand(xs)*elem(xs,ell))
    xs=[x-2*u,x-u,x,x+u]
    factor = (4*x-2*u if ell==1 else 2*(2*x-u)*(x**2-u*x-u**2))
    check(elem(xs,ell)-factor)
    xs=[a,x+u,x+2*u,x+3*u]
    E=elem(xs,ell)
    beta=(E.diff(a)/E).subs(a,x)
    M4=sp.Rational(11,6)/u-beta
    check((vand(xs)*E).diff(a).subs(a,x)+(vand(xs)*E).subs(a,x)*M4)
    gamma=1/(4*x+3*d) if F is C else 3/(4*x+d)
    pair=F(a).dot(G(x+d)-G(x))
    check(pair.diff(a).subs(a,x)+(3/d-gamma)*pair.subs(a,x))
    print(F.__name__, 'Vandermonde and derivative factors checked')
phi=(1+sp.sqrt(5))/2
check(elem([phi-2,phi-1,phi],2) - (5-3*phi))
print('initial three-point determinant checked')
