"""Exact tests for OnePole.md. Python, SymPy."""
from sympy import Poly, symbols, expand, cancel, diff, subresultants, resultant, gcd, wronskian
from functools import reduce

x,A,c,b=symbols("x A c b")
base=[1,x*x,x**4+c*x]
f0=64*x**6-32*c*x**3-3*c**2
f=(x-A)**4*f0+b*(-4*A**2*x+16*A*x**2+c-20*x**3)
assert cancel(wronskian(base+[x**6+3*c*x**3+b/(x-A)],x)*(x-A)**4/12-f)==0
assert expand(wronskian(base+[x**6+3*c*x**3+b*x],x)/12-f0-4*b*x)==0
print("Both Wronskians checked")
f=f.subs(c,1)
seq=subresultants(f,diff(f,x),x)
assert [Poly(u,x).degree() for u in seq]==list(range(10,-1,-1))
pol=[]
for t in Poly(seq[6],x).all_coeffs()+Poly(seq[7],x).all_coeffs():
    u=Poly(t,A,b)
    n=min(ij[1] for ij in u.monoms())
    pol.append(Poly(cancel(t/b**n),b,A).primitive()[1].as_expr())
print("Degrees in beta:",[Poly(u,b).degree() for u in pol])
res=[resultant(pol[1],p,b) for i,p in enumerate(pol) if i!=1]
g=reduce(gcd,res)
print("GCD of resultants:",g)
assert g!=0 and Poly(g,A).degree()==0
print("PASS")
