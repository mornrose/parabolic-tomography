"""Degree certificates from reduced orbits in F_p[x]. Python 3.9+, python-flint."""
import sys
from flint import nmod_poly
from math import isqrt
from itertools import combinations
from functools import reduce

def certificate(nodes, ds, prime):
    p=prime
    assert nodes>=2 and len(ds)==3 and len({d%p for d in ds})==3
    assert p>6*3**nodes and all(p%q for q in range(2,isqrt(p)+1))
    def poly(a):
        return nmod_poly(a,p)
    x=poly([0,1])
    L=[x**i for i in [0,1,2,4]]
    print('prime',p,'shape',ds,'nodes',nodes)
    print('n  raw_degree  gcd_degree  reduced_degree  W_finite  m_bound')
    facts=[1]
    def shift(L,t):
        if t==0: return L
        d=max(f.degree() for f in L)
        for j in range(len(facts),d+1):
            facts.append(j*facts[-1]%p)
        inv=[0]*(d+1)
        inv[d]=pow(facts[d],-1,p)
        for j in range(d,0,-1):
            inv[j-1]=inv[j]*j%p
        b=1
        c=[]
        for j in range(d+1):
            c.append(inv[j]*b%p)
            b=b*t%p
        g=poly(c)
        out=[]
        for f in L:
            m=f.degree()
            F=poly([int(f[j])*facts[j]%p for j in range(m,-1,-1)])*g
            y=poly([int(F[m-j])*inv[j]%p for j in range(m+1)])
            assert y(0)==f(t) and y(27)==f((27+t)%p)
            out.append(y)
        return out
    rows=[]
    for n in range(1,nodes+1):
        raw=max(f.degree() for f in L)
        g=reduce(lambda x,y:x.gcd(y),L)
        assert g.degree()>=0
        if g.degree()>0:
            L=[divmod(u,g)[0] for u in L]
        D=max(f.degree() for f in L)
        e=[0,1,2,4] if n%2 else [0,2,3,4]
        assert sorted(f.degree() for f in L)==[D-4+i for i in e]
        W=4*(D-4)+sum(e)-6
        bound=(6*W-6+3)//4
        rows.append((n,raw,g.degree(),D,W,bound))
        print(*rows[-1],flush=True)
        if n==nodes:break
        step=pow(n*(n+1),-1,p)
        A,B,C=[shift(L,d*step%p) for d in ds]
        minors={(i,j):A[i]*B[j]-A[j]*B[i] for i,j in combinations(range(4),2)}
        L=[]
        for h in range(4):
            i,j,k=[u for u in range(4) if u!=h]
            v=minors[i,j]*C[k]-minors[i,k]*C[j]+minors[j,k]*C[i]
            L.append(-v if h%2 else v)
        for r in (A,B,C):
            for t in (4,59):
                assert sum(int(f(t))*int(g(t)) for f,g in zip(r,L))%p==0
    return rows

if __name__=='__main__':
    nodes=int(sys.argv[1]) if len(sys.argv)>1 else 13
    p=int(sys.argv[2]) if len(sys.argv)>2 else 998244353
    for ds in [(-1,0,1),(-1,0,2)]:
        certificate(nodes,ds,p)
