"""Exact identities for the dual simple flex, over Q[e,x]. Requires SymPy."""
from sympy import Matrix, Rational, cancel, expand, factor, gcd, rem, symbols

x, y, e, d, b, T = symbols("x y e d b T")
D = Matrix([1, x**2, x**3, x**4])
F = d**3 - d - e
q = (y - x)**3 - (y - x) - e
H = Matrix([expand(q * (q.subs(y, 0) - y * q.diff(y).subs(y, 0))).coeff(y, j)
            for j in (0, 2, 3, 4)])
# Check the signed minors using interpolation in the d basis instead of evaluation.
C = D.subs(x, x+d).applyfunc(lambda z: rem(z, F, d))
M = Matrix([[z.coeff(d, i) for z in C] for i in range(3)])
for i in range(4):
    assert expand((-1)**i * M[:, [j for j in range(4) if j != i]].det() - H[i]) == 0
C = H.subs(x, x+b*d).applyfunc(lambda z: rem(z, F, d))
N = Matrix([[z.coeff(d, i) for z in C] for i in range(3)])
R = N.subs(b, -1)
B = R[:, 1:]
S = (N.diff(b).subs(b, -1) * D).applyfunc(expand)
A = 27*e**2 - 24*e*x**3 + 16*x**6 - 52*x**4 + 28*x**2 - 4
U = -81*e**2 - 18*e*x + 16*x**4 - 44*x**2 + 12
assert (R * D).applyfunc(expand) == Matrix.zeros(3, 1)
assert expand(B.det() - 9*A) == 0
assert expand((B.adjugate() * S)[0] - 3*x**2 * U) == 0
assert expand(B.adjugate()[0, 0] + 18*(4*x**2-1)) == 0
print("Dual pair determinant, obstruction and cofactor OK")
f = 36*x**6 - 97*x**4 + 28*x**2 - 1
h = 2*x*(12*x**4-35*x**2+10)/(9*(4*x**2+1))
g = 4782969*T**3 - 702756*T**2 + 19728*T - 64
J = A.diff(x)*U.diff(e) - A.diff(e)*U.diff(x)
for poly in (A, U, g.subs(T, e**2)):
    num, den = cancel(poly.subs(e, h)).as_numer_denom()
    assert gcd(den, f) == 1 and rem(num, f, x) == 0
for poly in (x, 4*x**2-1, J, A.diff(x), 27*e**2-4,
             27*e**2-(4-x**2)*(1-x**2)**2):
    num, den = cancel(poly.subs(e, h)).as_numer_denom()
    assert gcd(den, f) == gcd(num, f) == 1
assert int(g.coeff(T, 3)) % 11 != 0 and all(int(g.subs(T, i)) % 11 for i in range(11))
print("Transverse roots, regularity, irreducibility OK")
