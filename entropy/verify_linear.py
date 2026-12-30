"""Exact checks of the ordinary cubic, the early zero, and six flexes."""
from sympy import Matrix, symbols, Rational, factor, expand, prod, wronskian, sqrt
a,b,d,e,x,s,V=symbols('a b d e x s V')
Pp=lambda t: 3*t**2+s
w=lambda y,b: Matrix([[b**2*Pp(y),3*b*y,1]])
v=lambda z,a: Matrix([Rational(1,3),-a*z/3,a*a*(z*z+2*s/3)])/(a*a*Pp(z))
formula=(3*d*d-3*(b/a)*d*e+3*(b/a)**2*e*e+s*(2+(b/a)**2))/(3*Pp(d))
assert factor((w(e,b)*v(d,a))[0]-formula)==0
lagrange=lambda t:(v(d,a).dot(Matrix([3*t*t+s*a*a,-3*t,1])))
z=symbols('z')
assert factor(lagrange(z)-(z*z+a*d*z+a*a*(s+d*d))/(a*a*Pp(d)))==0
for k,i,j,expected in [(2,1,1,0),(1,1,1,Rational(1,27)),(2,1,0,Rational(1,8)),(3,0,1,Rational(32,75))]:
    f=formula.subs({a:1,b:Rational(k,k+2),s:-1,d:i,e:j})
    assert f==expected
    print('arrow',k,i,j,f)
def wr(p):
    return expand(wronskian(p,x))
assert wr([1,x*x,x**4,x**6-3*e*x])==768*x**6-144*e*x
assert wr([1,x*x,x**4+V*x,x**6+3*V*x**3])==768*x**6-384*V*x**3-36*V**2
print('Both scaled Wronskians verified')
for M,bound in [(3631512,2825433),(7174452,6020971)]:
    assert (sqrt(M)-Rational(899,4))**2>bound
print("PASS")

from sympy import cancel, gcd_list, Poly
L = Matrix([1,x,x**2,x**4])
for k,expected in enumerate([1,1,x*(x**2+Rational(1,36)),x],start=1):
    shift=Rational(1,k*(k+1))
    M=Matrix([list(L.subs(x,x+j*shift)) for j in (-1,0,1)])
    P=Matrix([(-1)**i*M[:,[j for j in range(4) if j!=i]].det().expand() for i in range(4)])
    g=Poly(gcd_list(list(P),x),x).monic().as_expr()
    assert expand(g-expected)==0
    print('gcd node',k+1,factor(g))
    L=(P/g).applyfunc(cancel)
print('Rational cancellations verified')
