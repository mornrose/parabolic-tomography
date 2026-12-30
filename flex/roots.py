"""Uniform good roots for fixed heights. Run python3 -B roots.py."""
from even import *
from sympy import subresultants
F0=F.subs(s,-1)
R=resultant(P,P.subs(d,d+x),d).subs(s,-1)
BAD=rem((F.diff(x)*G*K[1]*W).subs(s,-1)*R,F0,x)
subs=subresultants(F0,BAD,x)
assert [Poly(q,x).degree() for q in subs]==list(range(6,-1,-1))
coeffs=Poly(subs[-2],x).all_coeffs()
q=gcd(gcd(coeffs[0],coeffs[1]),subs[-1])
assert Poly(q,e).monic()==Poly((e**2-Rational(4,27))**7,e).monic()
print('gcd of last two subresultant coefficients',factor(q))
print('resultant',factor(subs[-1]))
z=symbols('z')
T=(z-1)**2*(z+2)**2*(2*z+1)**2/(27*(z**2+z+1)**3)
r0=Poly(subs[-1],e)
assert all(i%2==0 for (i,),c in r0.terms())
r=Poly(sum(c*x**(i//2) for (i,),c in r0.terms()),x)
assert set(r.ground_roots())=={Rational(1,81),Rational(4,27),Rational(4,2187)}
for t in r.ground_roots():
    print(t,Poly((T-t).as_numer_denom()[0],z).ground_roots())
    assert not any(v>0 for v in Poly((T-t).as_numer_denom()[0],z).ground_roots())
