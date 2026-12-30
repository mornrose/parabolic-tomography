"""Three layers in the residue field of the equal-spacing proof.
Pure Python, characteristic 379. All indices of coordinates start at zero.
"""
from itertools import permutations
from math import prod
p=379
phi=360
assert (phi**2-phi-1)%p==0 and all(p%i for i in range(2,20))
def inv(a):
    return pow(a,-1,p)
def det(M):
    n=len(M)
    return sum((-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))*
               prod(M[i][t[i]] for i in range(n))
               for t in permutations(range(n)))%p
def cofactor(A,i,j):
    return (-1)**(i+j)*det([r[:j]+r[j+1:] for k,r in enumerate(A) if k!=i])%p
def solve(A,b):
    d=inv(det(A))
    return [sum(cofactor(A,j,i)*v for j,v in enumerate(b))*d%p for i in range(len(b))]
def triple(T):
    return [(-1)**i*det([r[:i]+r[i+1:] for r in T])%p for i in range(4)]
def add(*vs):
    return [sum(c)%p for c in zip(*vs)]
def mul(a,v):
    return [a*b%p for b in v]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%p
def derivative(f,rows,drows):
    return sum((f(rows[:k]+[drows[k]]+rows[k+1:]) for k in range(len(rows))),0)%p
def curve(j,t,k=0):
    from math import comb
    return [comb(m,k)*pow(t,m-k,p)%p if m>=k else 0 for m in
            ([0,2,3,4] if j%2 else [0,1,2,4])]
def matrix(j,x,z=None,dz=None):
    h=inv(j)
    rows=[curve(j,x+i*h) for i in range(-2,3)]
    if z is not None:
        rows[0]=z
    dr=[curve(j,x+i*h,1) for i in range(-2,3)] if dz is None else [dz]+[[0]*4]*4
    H=[triple(rows[k:k+3]) for k in range(3)]
    dH=[add(*(triple(rows[k:i]+[dr[i]]+rows[i+1:k+3]) for i in range(k,k+3))) for k in range(3)]
    return H,dH
def root(j,x,H,dH):
    h=inv(j)
    assert all(any(r) for r in H)
    G=[row[1:] for row in H]
    assert det(G)==0
    den=derivative(det,G,[r[1:] for r in dH])
    assert den
    assert all(dot(row,curve(j,x))==0 for row in H)
    s=[(k-1)*dot(row,curve(j,x,1))%p for k,row in enumerate(H)]
    U=[0]+[-2*sum(cofactor(G,k,i)*v for k,v in enumerate(s))*inv(den)%p for i in range(3)]
    direction=add(curve(j,x+h),mul(-1,curve(j,x)))
    idx=next(i for i,v in enumerate(direction) if v)
    scale=U[idx]*inv(direction[idx])%p
    assert scale and U==mul(scale,direction)
    assert det([curve(j,x,k) for k in range(3)]+[U])
    return scale,U
def dual(j,y,U):
    # j is the previous pair; E^T M has rows pairing with the next curve.
    rows=[curve(j,y,k) for k in range(3)]+[U]
    anti=[1,-6,8,-3] if j%2 else [-3,8,-6,1]
    B=[[(r[3-i]*anti[3-i])%p for i in range(4)] for r in rows]
    return solve(B,[0,0,1,0]), solve(B,[0,0,0,-1])
scale,U=root(1,phi,*matrix(1,phi))
print('layer 1, direction multiplier',scale)
assert scale==198
centers={0}
y=0
branches=[((),U)]
for j in range(1,4):
    h=inv(j)
    if j==1:
        assert all((phi+i)%p for i in range(-2,3))
        x=phi
    else:
        x=(y+2*h)%p
        assert all((y+i*h)%p not in centers for i in range(1,5))
        new=[]
        for path,U in branches:
            A,B=dual(j-1,y,U)
            # The determinant is affine in z^3. Obtain the two coefficients.
            def value(t):
                H,_=matrix(j,x,add(A,mul(t,B)))
                return det([row[1:] for row in H])
            c0=value(0)
            c3=(value(1)-c0)%p
            assert c0*c3%p
            zs=[z for z in range(1,p) if (c0+c3*z**3)%p==0]
            assert len(zs)==3
            for z in zs:
                H,dH=matrix(j,x,add(A,mul(z**3,B)),mul(3*z*z,B))
                s,V=root(j,x,H,dH)
                print('layer',j,'path',path+(z,),'multiplier',s)
                new.append((path+(z,),V))
        branches=new
    centers={(c+t*h)%p for c in centers for t in range(-2,3)} | {
        t*h%p for t in (0,phi,-phi,phi-1,1-phi,inv(2),-inv(2))}
    y=x
assert len(branches)==9
print('PASS')
