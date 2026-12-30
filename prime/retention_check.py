"""Degree verification over the rationals and three residue fields."""
from flint import nmod_poly, fmpq_poly, fmpq
from functools import reduce
def trajectory(p,n):
    x = nmod_poly([0,1],p) if p else fmpq_poly([0,1])
    P = [x**i for i in (0,1,2,4)]
    W = [1]
    for s in range(1,n):
        a = pow(s*(s+1),-1,p) if p else fmpq(1,s*(s+1))
        L,R = [q(x-a) for q in P],[q(x+a) for q in P]
        def det(i,j,k):
            return (L[i]*(P[j]*R[k]-P[k]*R[j])-L[j]*(P[i]*R[k]-P[k]*R[i])
                    +L[k]*(P[i]*R[j]-P[j]*R[i]))
        Q = [(-1)**i*det(*(j for j in range(4) if i!=j)) for i in range(4)]
        g = reduce(lambda z,w:z.gcd(w),Q)
        P = [q//g for q in Q]
        W.append(3*W[-1]-4*g.degree())
        assert W[-1] == 4*max(q.degree() for q in P)-(13 if s%2 else 15)
    return W
assert trajectory(0,5) == [1,3,9,15,41]
assert trajectory(65537,12)[4:] == [41*3**i for i in range(8)]
assert trajectory(17,7)[-1] == 205 and trajectory(13,12)[-1] == 39251

for p,n in [(0,5),(65537,12),(17,7),(13,12)]:
    print(p or 'QQ', *trajectory(p,n))
print('PASS')
