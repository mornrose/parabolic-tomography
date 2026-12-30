"""Check the normalized quartic and the h-dependent expansions in Extend.md."""
from sympy import Matrix, expand, factorial, symbols
h,w,t,A,B,C,z,u=symbols('h w t A B C z u',nonzero=True)
def trunc(p,n):
    return sum(expand(p).coeff(h,k)*h**k for k in range(n+1))
def tex(p,n):
    return trunc(sum(p**j/factorial(j) for j in range(n+1)),n)
# lambda is represented by u, a=Ah/u, b=Bh/u, tau=-2Ch²/u².
# Z/u = t + C h² t²/u + O(h^4).
T=t+C*h**2*t**2/u
L=trunc(sum(T**j*(h*A)**(j-1)/factorial(j) for j in range(1,4)),2)
M=tex(h*w*t+C*h*h*t*t,3)
N=trunc(M*sum(T**j*(-h*B)**(j-1)/factorial(j) for j in range(1,4)),2)
Mh=expand(M-1-h*w*L)
Nh=expand(N-L)
q2=w**2/2+C-w*A/2
q3=w**3/6+w*C-w*A**2/6
r2=w-(A+B)/2
r3=w**2/2-w*B/2+B**2/6+C-A**2/6
assert expand(Mh.coeff(t,2).coeff(h,2)-q2)==0
assert expand(Mh.coeff(t,3).coeff(h,3)-q3)==0
assert expand(Nh.coeff(t,2).coeff(h,1)-r2)==0
assert expand(Nh.coeff(t,3).coeff(h,2)-r3)==0
rows=[-2,-1,0,1]
D=Matrix([[1,L.subs(t,i),Mh.subs(t,i),Nh.subs(t,i)] for i in rows])
det=expand(D.det(method='domain-ge'))
assert all(det.coeff(h,i)==0 for i in range(4))
assert expand(det.coeff(h,4)-12*(q2*r3-r2*q3))==0
Q=z**4-(A**2+B**2)*z**2/2+(A**2-B**2)**2/16+2*(B**2-A**2)*C+12*C**2
assert expand(det.coeff(h,4).subs(w,z+(A+B)/2)-Q)==0
print("quartic, expansion and determinant agree")
