"""Offline algebra and quadrature checks. Does not assume or prove convergence of the family."""
from itertools import product
import sympy as s
import mpmath as mp
x, y, d, u, v, a = s.symbols('x y d u v a')
J=s.zeros(4)
for i in range(4):
    J[i,3-i]=s.binomial(3,i)
def Z(z):
    return s.Matrix([1,z,z**2,z**3])
def V(m,z):
    return Z(x).diff(x,3-m).subs(x,z)*s.factorial(m)/6
def B(r,t):
    return (r.T*J*t)[0]
for i,j in product(range(4),repeat=2):
    expected=0 if i+j<3 else s.factorial(i)*s.factorial(j)*(u+v)**(i+j-3)/(6*s.factorial(i+j-3))
    assert s.expand(B(V(i,u),V(j,v))-expected)==0
print("16 bilinear identities passed")
# Truncated interchange. Put u=r(t)/w(t), w(s)/w(t)=W.
def cut(f):
    return s.series(f,d,0,3).removeO().expand()
W=cut(s.sqrt(1+2*d*u-d**2))
dp=cut(d/W)
u2=cut((d-u)/W)
Wback=cut(s.sqrt(1+2*dp*u2-dp**2))
assert cut(W*Wback)==1 and cut(dp/Wback)==d
for i in range(1,4):
    for j in range(3):
        assert cut(W**i*Wback**i*dp**j)-cut(dp**j)==0
print("Order-two exchange and weights passed")
m=s.Function('m')(x)
U=s.Function('U')(x)
W=s.wronskian([m,m*U,m*U**2],x)
assert s.simplify(W/2-m**3*U.diff()**3)==0
print("Local Wronskian passed")
# Differentiate the moving hyperplanes, solve for the x-coordinate in the flex model.
a1,a2,a3=s.symbols('a1 a2 a3')
for ds in [(-1,0,1),(-3,1,2),(-4,-1,5),(-8,3,5)]:
    p=s.prod(d-r for r in ds)
    S=p.expand().coeff(d,1)
    E=s.prod(ds)
    rows=[]
    rhs=[]
    for r in ds:
        p0=s.expand(p.subs(d,y-(x-r))*(y+3*(x-r)))
        row=[p0.coeff(y,k) for k in [1,2,4]]
        rows.append(row)
        rhs.append(r*sum(t*k*x**(k-1) for t,k in zip(row,[1,2,4])))
    f=(s.Matrix(rows).inv()*s.Matrix(rhs))[0]
    assert s.cancel(f-(4*S*x-9*E)/(24*x**2+6*S))==0
print("Four derivative tests passed")
mp.mp.dps=42
pi=mp.pi
ii=mp.j
def integ(g):
    return mp.quad(g,[-mp.inf,-6,-2,-1,0,1,2,6,mp.inf])
def P(sign,func,t,c):
    kernel=mp.csc if sign==1 else mp.cot
    def g(v):
        z=c+ii*v
        return func(z)*(kernel(pi*(z-t)/2)+sign*kernel(pi*(z+t)/2))/4
    return integ(g)
def f(t):
    return mp.exp(t*t)/t
def even(t):
    return mp.exp(t*t)
def test(c,y):
    t=ii*y
    r1=abs(P(-1,lambda z:f(z)+f(1-z),t,c)-(f(t)-pi*mp.cot(pi*t)))
    r2=abs(P(+1,even,t,c)-even(t))
    g=lambda z:mp.exp(-z*z/4)*mp.sech(z)*mp.cos(y*z)
    r3=abs(P(+1,lambda z:even(1-z),t,c)-integ(g)/(2*mp.sqrt(pi)))
    print("c =",c,"y =",y,"errors",*[mp.nstr(u,4) for u in (r1,r2,r3)])
    assert max(r1,r2,r3)<mp.mpf('1e-29')
for c,y in [('.4','.23'),('.5','.91'),('.62','1.27')]:
    test(mp.mpf(c),mp.mpf(y))
print('PASS')
