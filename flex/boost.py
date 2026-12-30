"""Prime-window bounds for heights 1 and 2. Finite certificates."""
import sys
from fractions import Fraction as Q
from math import factorial
from mod import run
def good(p,t):
    if (t*(1+t)*(1+t+t*t))%p==0:return False
    E=((t-1)**2*(t+2)**2*(2*t+1)**2*pow(27*(t*t+t+1)**3,-1,p))%p
    return all(q%p!=0 for q in (
        9*81*E-9,27*E-4,2187*E-4,
        2592*E**2-207*E+4,4782969*E**3-702756*E**2+19728*E-64,
        43046721*E**3-6554439*E**2+253719*E-625,
        403583419*E**3-65486828*E**2+3063184*E-40000,
        459165024*E**4-10791736191*E**3+2227374936*E**2-20875500*E+62500,
        8862938119652501095929,67108864))
primes=[17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
def check(t):
    bounds={}
    for j in range(1,16):
        W=3**(j-1) if t==2 or j<=3 else (15 if j==4 else 41*3**(j-5))
        bounds[j]=W
    for p in primes:
        if not good(p,t): continue
        row=run(15,p,t)
        for j,w in enumerate(row,1):
            n=p+j
            bounds[n]=max(bounds.get(n,0),24*w)
    m={n:(6*w-6+3)//4 for n,w in bounds.items()}
    def margin(R):
        return sum(M*Q(4*R-4*n*n+1,4*R+4*n*n-1) for n,M in m.items())-R*R
    a=max(m)**2
    b=100000
    assert margin(a)>0>margin(b)
    while b-a>1:
        r=(a+b)//2
        if margin(r)>0:a=r
        else:b=r
    r=a-8
    assert sum(Q(64**j,factorial(j)) for j in range(65))>r**4
    print('shape',t,'nodes',len(m),'sum',sum(m.values()),'R',a,'margin >',int(margin(a)),'energy >',r*r-2)
if __name__=='__main__':
    for t in (1,2):
        print('shape',t,'good primes',[p for p in primes if good(p,t)])
        check(t)
