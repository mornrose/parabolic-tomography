"""Exact independent checks on the two double-step formulas. Runs offline."""
import sympy as s
x,y,t,d,a,b,p,q,u,v,z = s.symbols('x y t d a b p q u v z')
D=(-1,0,1)
def A(a):
    return s.Matrix([[0,-a**4,2*a**2,-1],[a**4,0,3,0],[-2*a**2,-3,0,0],[1,0,0,0]])
def C(x):
    return s.Matrix([1,x**2,x**4,x**6])
def S(x):
    return 4*x*s.Matrix([0,p+q,2*q*x**2+a**2*(p-q),
                -3*(p-q)*x**4+a**2*(3*p+q)*x**2+a**4*(p-3*q)])/3
base=s.prod(y-(x+a*i)**2 for i in D)
delta=sum(-2*(x+a*i)*(p/a*x*i+q*i*i)*s.prod(y-(x+a*j)**2 for j in D if j!=i) for i in D)
def coeff(f):
    return s.Matrix([f.expand().coeff(y,k) for k in range(4)])
assert (A(a)*C(x)-coeff(base)).applyfunc(s.cancel)==s.zeros(4,1)
assert (A(a)*S(x)-coeff(delta)).applyfunc(s.cancel)==s.zeros(4,1)
print("Perturbed cubic interpolation passed")
Y=[(x+b*i)**2 for i in D]
H=A(b)*C(x)
F=s.cancel(sum(H.dot(S(x+b*i))/s.prod(Y[i+1]-Y[j+1] for j in D if i!=j) for i in D)/3)
r=s.cancel(F*(x-b/2)).subs(x,b/2)
Delta=b**2-a**2
assert s.cancel(r+Delta*(p*Delta+3*q*a**2)/(9*b**2))==0
assert s.cancel(F+F.subs(x,-x))==0
assert s.denom(s.cancel(F*x*(x*x-b*b/4))).has(x)==False
az=1/(z*(z+1))
bz=az.subs(z,z+1)
beta=az**3*(z**2-z-1)/2
res=s.cancel(r.subs({p:az*az.diff(z),q:beta,a:az,b:bz})*(z+1)**4).subs(z,-1)
assert res==-s.Rational(2,3)
print("Top pole of residue at x=b/2:",res)
# Seed (1,x,x^2,x^4), shifts are roots of d^3+u*d-v
c=x+b*d
P=((y-c)**3+u*a*a*(y-c)-v*a**3)*(y+3*c)
rows=[]
for k in [0,1,2,4]:
    R=s.rem(P.expand().coeff(y,k),d**3+u*d-v,d).expand()
    rows.append([R.coeff(d,i) for i in range(3)])
M=s.Matrix(rows).T
xx=s.cancel(-M[:,[0,2,3]].det()/M[:,[1,2,3]].det())
assert s.cancel(xx-x-(2*u*(a*a-b*b)*x-3*v*(a**3+b**3))/(24*x*x+(8*b*b-2*a*a)*u))==0
print("Two-step coordinate for (0,1,2,4) passed")
print('PASS')
