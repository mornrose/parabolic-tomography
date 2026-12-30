"""Supplementary exact checks. Requires SymPy and python-flint."""
from sympy import symbols, discriminant, expand, cancel, factor
from mod import run
from fractions import Fraction
x,e,z=symbols('x e z')
A=27*e**2-24*e*x**3+16*x**6-52*x**4+28*x**2-4
def Q(t):
    return 459165024*t**4-10791736191*t**3+2227374936*t**2-20875500*t+62500
assert expand(discriminant(A,x)-2**24*(4-27*e**2)*Q(e**2))==0
R=32962300*z**4+160963680*z**3+119949432*z**2-8528000*z+187500
assert cancel(3*(1+z)**4*Q(4*z/(27*(1+z)))-R)==0
assert 8528000**2-4*119949432*187500 == -17235290000000
print("Discriminant and positivity certificate passed")
assert run(7,17,1)[-1]==205
w=run(15,67,3)
assert w==[1,3,9,27]+[77*3**i for i in range(11)]
print('W15',w[-1],'D15',(w[-1]+15)//4,'m15 >=',(6*w[-1]-6)//4)
R=2990
m=[(6*g-6+3)//4 for g in w]
def margin(T):
    return sum(a*Fraction(4*T-4*j*j+1,4*T+4*j*j-1) for j,a in enumerate(m,1))-T*T
while margin(R+1)>0:R+=1
while margin(R)<0:R-=1
print('Special shape energy:', 'R=',R,'margin>',int(margin(R)),'energy>',(R-6)**2-2)
print('PASS')
