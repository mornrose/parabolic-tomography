"""Check the shape perturbation of the folded cubic. Requires SymPy."""
from sympy import Matrix, Rational, symbols, factor, prod, expand, zeros

x, y, a, e = symbols("x y a e")
indices = (-1, 0, 1)


def matrix(t):
    return Matrix([[0, -t**4, 2*t**2, -1], [t**4, 0, 3, 0],
                   [-2*t**2, -3, 0, 0], [1, 0, 0, 0]])


def curve(t):
    return Matrix([1, t**2, t**4, t**6])


def hyperplane(t, u):
    return matrix(t) * curve(u)


def direction(t, i):
    f = prod(y-(x+t*r)**2 for r in indices if r != i)
    return -3*matrix(t).inv()*Matrix([expand(f).coeff(y, k) for k in range(4)])


def source(t):
    return Matrix([0, 0, -2*t**3*x, 2*t**3*x*(x**2-3*t**2)])


def step(R, t):
    S = source(t)
    for i in indices:
        D = prod((x+t*i)**2-(x+t*r)**2 for r in indices if r != i)
        S += direction(t, i)*hyperplane(t, x).dot(R.subs(x, x+t*i))/(3*D)
    return S.applyfunc(factor)


from sympy import resultant
z = symbols("z")
q = resultant(z**3-a**2*z-e*a**3, y-(x+z)**2, z)
coeff = Matrix([expand(q).coeff(y, k) for k in range(4)])
assert (coeff.subs(e,0)-hyperplane(a,x)).applyfunc(expand) == zeros(4,1)
assert (matrix(a).inv()*coeff.diff(e).subs(e,0)-source(a)).applyfunc(expand) == zeros(4,1)
R = zeros(4,1)
for k in range(1,4):
    R = step(R,Rational(1,k*(k+1)))
den = 18*x*(12*x-1)*(12*x+1)*(24*x-1)*(24*x+1)
assert factor(R[1]*den-1008*x**2+277) == 0
assert all(factor(u*den).is_polynomial(x) for u in R)
pole = Rational(1,12)
U = R.applyfunc(lambda f: factor((x-pole)*f).subs(x,pole))
assert U == Matrix([0,-Rational(5,2),-Rational(5,72),-Rational(35,41472)])
assert hyperplane(Rational(1,20),Rational(2,15)).dot(U) == Rational(133,162000)
print("Shape perturbation, all three denominators, residue and last projection passed.")

# Vary the initial curve, keeping the triple fixed.
R = Matrix([0,0,0,x])
for k in range(1,4):
    a0=Rational(1,k*(k+1))
    R=(step(R,a0)-source(a0)).applyfunc(factor)
den=x*(9*x*x-1)*(16*x*x-1)*(36*x*x-1)*(144*x*x-25)*(144*x*x-1)*(576*x*x-1)
assert all(factor(u*den).is_polynomial(x) for u in R)
pole=Rational(5,12)
U=R.applyfunc(lambda f:factor((x-pole)*f).subs(x,pole))
assert U==Matrix([0,Rational(182,405),Rational(1183,7290),Rational(166621,4199040)])
assert hyperplane(Rational(1,20),Rational(7,15)).dot(U)==-Rational(263263,82012500)
print("Equal spacing, input perturbation passed.")
