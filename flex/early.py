"""Classify all real shapes through node 5. Run with Python 3 + SymPy."""
from pathlib import Path
import sympy as s
x,e,d=s.symbols('x e d')
P60file=Path(__file__).with_name('shape60.txt')

def transform(P,k):
    a=s.Rational(6,k*(k+1))
    vals=[]
    for u in P:
        f=s.Poly(s.rem(u.subs(x,x+a*d),d**3-d-e,d),d)
        vals.append([f.nth(i) for i in range(3)])
    A=s.Matrix(vals).T
    out=[A[:,[i for i in range(4) if i!=j]].det().expand() for j in range(4)]
    return [s.Poly(z,x,domain=s.QQ[e]).monic().as_expr() for z in out]

def poly(a):
    return s.Poly(a,e,domain=s.QQ)

P=[x**i for i in (0,1,2,4)]
P2=1323*e**2+20
P4=80838081*e**4+845820*e**2+28672
predicted=[1,P2,e**4*P2**3*P4,e**14*P2**9*P4**3]
for k in range(1,5):
    P=transform(P,k)
    R=None
    for j in (1,2,3):
        if k==4 and j==1:
            sub=s.subresultants(P[0],P[j],x)
            L=s.Poly(sub[-2],x)
            assert L.degree()==1
            f=sub[-1]
        else:
            f=s.resultant(P[0],P[j],x)
        R=f if R is None else s.gcd(R,f)
    print('node',k+1,'degrees',[s.degree(p,x) for p in P],
          'projection gcd degree',s.degree(R,e),flush=True)
    quotient,remainder=divmod(poly(R),poly(predicted[k-1]))
    assert remainder.is_zero
    if k<4:
        assert quotient.degree()==0
P60=quotient.clear_denoms(convert=True)[1].primitive()[1]
if P60.LC()<0:
    P60=-P60
assert P60.degree()==60 and P60.is_irreducible
assert P60.as_expr()==s.sympify(P60file.read_text())
P60=P60.set_domain(s.QQ)
assert P60.as_expr()==P60.as_expr().subs(e,-e)
print('real intervals',P60.intervals(eps=s.Rational(1,10**14)))
assert P60.count_roots(-s.oo,s.oo)==2
assert P60.count_roots(s.Rational(33718,10**6),s.Rational(33719,10**6))==1
u,v=map(poly,L.all_coeffs())
assert u.gcd(P60).degree()==0
r=(-v*u.invert(P60)).rem(P60)
for f in P:
    b=poly(0)
    for coeff in s.Poly(f,x).all_coeffs():
        b=(r*b+poly(coeff)).rem(P60)
    assert b.is_zero
print('P60 irreducible; four evaluations vanish and common divisor linear')


def T(t):
    t=s.sympify(t)
    return (t-1)**2*(t+2)**2*(2*t+1)**2/(27*(t*t+t+1)**3)

S=s.Poly(sum(P60.nth(2*i)*e**i for i in range(31)),e)
lo,hi=(s.Rational(n,10**13) for n in (11067187328742,11067187328743))
assert S.eval(T(lo))*S.eval(T(hi))<0
print('theta bracket',lo,hi)
assert s.denom(T(3))%67==24
assert int(s.numer(T(3))*pow(24,-1,67))%67==59
assert (27*59-4)%67==48 and S.diff().eval(59)%67==55
assert int(P60.LC())%67 and int(S.eval(T(3))*s.denom(T(3))**30)%67==0
print("shape 3 mod 67 certified")
L=s.Matrix([x**i for i in (0,1,2,4)])
for k in range(1,5):
    a=s.Rational(6,k*(k+1))
    A=s.Matrix([list(L.subs(x,x+j*a)) for j in (-1,0,1)])
    raw=[A[:,[i for i in range(4) if i!=j]].det().expand() for j in range(4)]
    h=s.Poly(s.gcd_list(raw,x),x).monic().as_expr()
    assert h==[1,1,x**3+x,x][k-1]
    print('equal spacing',k+1,'gcd',s.factor(h))
    for z in s.roots(h,x):
        mat=A.subs(x,z)
        assert mat.rank()==2
        print('row relation at',z,mat.T.nullspace()[0].T)
    L=s.Matrix([s.Poly(s.cancel(z/h),x).monic().as_expr() for z in raw])
print("PASS")
