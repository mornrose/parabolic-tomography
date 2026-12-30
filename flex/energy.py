"""Check the simultaneous Blaschke estimates by rational arithmetic."""
from fractions import Fraction
from math import factorial
from pathlib import Path
records=Path(__file__).with_name('fp53.txt').read_text().splitlines()
rows={int(r.split()[1]):list(map(int,r.split()[2:])) for r in records if r.startswith('53 ')}
assert sorted(rows)==[0,1,2,3,4,5,6,7,10,11]
Wmin=[min(col) for col in zip(*rows.values())]
Wmax=[3**k for k in range(15)]
assert [k for k,v in rows.items() if v==Wmax]==[0,2,3,5,7,11]
assert all(len(row)==15 for row in rows.values())
for W,R in [(Wmin,2111),(Wmax,3062)]:
    m=[(6*w-6+3)//4 for w in W]
    A=sum(M*Fraction(4*R-(4*n*n-1),4*R+(4*n*n-1)) for n,M in enumerate(m,1))
    assert A>=R**2
    r=R-6
    assert sum(Fraction(36**i, factorial(i)) for i in range(37))>r**4
    print('m',*m,'sum',sum(m),'R',R,'A-R^2 >',int(A-R**2),'energy >',r**2-2)
