"""Degree certificates for every rational shape by reduction to P1(F_p)."""
import sys
from flint import nmod_poly
from itertools import combinations
from functools import reduce
from math import isqrt
def orbit(p):
    unseen=set(range(1,p))
    out={0: [0,p-1,'inf']}
    unseen.discard(p-1)
    while unseen:
        theta=min(unseen)
        u,v=pow(theta,-1,p),pow(-theta-1,-1,p)
        others={theta,u,p-1-theta,p-1-u,v,p-1-v}
        assert others<=unseen
        out[theta]=sorted(others)
        unseen-=others
    return out
def run(n,p,theta,verbose=True):
    assert n<p and p>5 and all(p%u for u in range(2,isqrt(p)+1))
    X=nmod_poly([0,1],p)
    L=[X**i for i in (0,1,2,4)]
    W=[1]
    def shift(f,t):
        if t%p==0:return f
        y=f(X+t)
        assert all(y(z)==f((z+t)%p) for z in (0,3,8))
        return y
    for k in range(1,n):
        a=pow(k*(k+1),-1,p)
        A,B=[shift(u,-a) for u in L],L
        C=[shift(u,theta*a) for u in L] if theta else [u.derivative() for u in L]
        M={(i,j):A[i]*B[j]-A[j]*B[i] for i,j in combinations(range(4),2)}
        L=[]
        for h in range(4):
            i,j,t=[u for u in range(4) if u!=h]
            v=M[i,j]*C[t]-M[i,t]*C[j]+M[j,t]*C[i]
            L.append(-v if h%2 else v)
        g=reduce(lambda x,y:x.gcd(y),L)
        assert g.degree()>=0
        if g.degree():L=[u//g for u in L]
        d=sorted(u.degree() for u in L)
        expect=[0,2,3,4] if k%2 else [0,1,2,4]
        assert [u-d[0] for u in d]==expect
        for row in (A,B,C):
            assert all(sum(int(f(z))*int(v(z)) for f,v in zip(row,L))%p==0 for z in (0,3,8))
        w=sum(d)-6
        assert w==3*W[-1]-4*g.degree()
        W.append(w)
    if verbose:print(p,theta,*W,flush=True)
    return W
if __name__=="__main__":
    n=int(sys.argv[1])
    for p in map(int,sys.argv[2:]):
        print('p',p,'orbits',orbit(p),flush=True)
        res=[run(n,p,t) for t in orbit(p)]
        mins=[min(col) for col in zip(*res)]
        print("minimum W",p,*mins,flush=True)
        print("m",p,*[(6*w-6+3)//4 for w in mins],flush=True)
