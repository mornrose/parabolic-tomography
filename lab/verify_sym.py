"""Exact checks for sym.md, sections 1, 4, 5. Requires Python 3 and SymPy."""
import sympy as s

x, z = s.symbols("x z")
nodes = (-1, 0, 1)
half = s.Rational(1, 2)


def C(t):
    return s.Matrix([1, t**2, t**4, t**6])


def H(t):
    return s.Matrix([-(t**3-t)**2, 3*t**4+1, -3*t**2-2, 1])


def D(t):
    return C(x).diff(x).subs(x, t)


def rows(function):
    return s.Matrix([list(function(d)) for d in nodes])


def simplify(matrix):
    return matrix.applyfunc(lambda element: s.factor(s.cancel(element)))


def check_order(term, point, order):
    expression = s.cancel(term * (x-point)**order)
    assert s.denom(expression).subs(x, point) != 0
    return expression


def residue(term, point, order=1):
    expression = check_order(term, point, order)
    return s.factor(expression.diff(x, order-1).subs(x, point)/s.factorial(order-1))


for d in nodes:
    assert s.expand(H(x).dot(C(x+d))) == 0

U = rows(lambda d: H(x-d))[:, 1:]
Y = rows(lambda i: C(x+i))[:, :3]
w = simplify(U.inv()[0, :])
P = s.Matrix([0]).col_join(simplify(
    U.inv() * s.Matrix([d*H(x-d).dot(D(x)) for d in nodes])
))
assert simplify(3*P - s.Matrix([0, -4, -4, 4*(3*x**4-3*x**2-1)])) == s.zeros(4, 1)
K = {}
for d in nodes:
    K[d] = simplify(
        -w[d+1] * (d*D(x)-P)[:3, 0].T * Y.inv().subs(x, x-d)
    )

for term in [*w, *K[-1], *K[0], *K[1]]:
    check_order(term, 2, 0)
assert K[1][0].subs(x, 2) == -s.Rational(5, 216)
print("x=2, multiplier", K[1][0].subs(x, 2))

for point, expected in [(3*half, s.Matrix([[-1, 1, 0]])/36),
                        (1, s.Matrix([[1, 0, -1]])/24)]:
    for term in [*w, *K[-1], *K[0]]:
        check_order(term, point, 0)
    result = K[1].applyfunc(lambda term: residue(term, point))
    assert result == expected
    print("x =", point, "row residues", result)

u, v, w3, w5 = s.symbols("u v w3 w5")


def local_f(t):
    point = t.subs(x, half)
    if abs(point) == half:
        return u + v*(s.sign(point)*t-half)
    assert abs(point) in (3*half, 5*half)
    return w3 if abs(point) == 3*half else w5


def R(t):
    return D(t)*local_f(t)/2


row_residues = []
for d in nodes:
    check_order(w[d+1], half, 1)
    term = w[d+1]*d*H(x-d).dot(R(x).diff(x))
    for i in nodes:
        t = x-d+i
        order = {half: 2, 3*half: 1, 5*half: 0}[abs(t.subs(x, half))]
        check_order(K[d][i+1], half, order)
        term += K[d][i+1]*H(x-d).dot(R(t))
    row_residues.append(residue(term, half, 2))
assert row_residues == [0, w3/12, s.factor((w3-2*u)/12)]
assert s.expand(sum(row_residues)-(w3-u)/6) == 0
print("x=1/2, row residues", row_residues)

a = 1/(z*(z+1))
b = a.subs(z, z+1)
B = a**3*(z**2-z-1)/2
assert s.cancel(a+b-2/(z*(z+2))) == 0
assert s.cancel(a.diff(z)*b+B+B.subs(z, z+1)-(z**2-2*z-4)/(z**3*(z+2)**3)) == 0
print("Central shifts verified")
print("PASS")
