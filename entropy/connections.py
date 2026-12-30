"""Exact checks for prime-poles.md. Requires only Python and SymPy."""
from sympy import Matrix, Rational, symbols, factor, prod, expand, zeros

x, y, a, b = symbols("x y a b")
indices = (-1, 0, 1)
signs = (-1, 1)


def matrix(t):
    return Matrix([[0, -t**4, 2*t**2, -1], [t**4, 0, 3, 0],
                   [-2*t**2, -3, 0, 0], [1, 0, 0, 0]])


def curve(t):
    return Matrix([1, t**2, t**4, t**6])


def hyperplane(t, u):
    return matrix(t) * curve(u)


def coefficients(f):
    return Matrix([expand(f).coeff(y, k) for k in range(4)])


def direction(i):
    f = prod(y-(x+a*r)**2 for r in indices if r != i)
    return (-3*matrix(a).inv()*coefficients(f)).applyfunc(factor)


assert hyperplane(a, x) == coefficients(prod(y-(x+a*i)**2 for i in indices))
for i in indices:
    v = direction(i)
    assert tuple(v[:2]) == (0, 1)
    for j in indices:
        d = prod((x+a*i)**2 - (x+a*r)**2 for r in indices if r != i)
        residual = (matrix(a)*v).dot(curve(x+a*j))
        assert expand(residual + (3*d if i == j else 0)) == 0
    for j in signs:
        connection = hyperplane(b, x-b*j).dot(v)
        if i:
            expected = (a-i*j*b)*(a-2*i*j*b)*(2*x-i*a-j*b)*(2*x-i*a-2*j*b)
        else:
            expected = -2*(a**2-b**2)*(-3*a**2+2*b**2-6*j*b*x+4*x**2)
        assert expand(connection-expected) == 0

rows = Matrix([list(hyperplane(a, x-a*i))[1:] for i in indices])
det = factor(rows.det())
assert not factor(det/(a**3*x*(2*x-a)*(2*x+a))).free_symbols
assert det != 0
print("Three projection rows, determinant:", det)
print("Interpolation directions and all six connection factors passed.")
