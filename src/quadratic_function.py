import math


class QuadraticFunction:
    """The quadratic function f(x) = a*x^2 + b*x + c."""

    def __init__(self, a, b, c):
        # With a == 0 the function would be linear, not quadratic.
        if a == 0:
            raise ValueError("Coefficient 'a' must not be 0.")
        self.a = a
        self.b = b
        self.c = c

    def value(self, x):
        # Return f(x).
        return self.a * x**2 + self.b * x + self.c

    def discriminant(self):
        # Return delta = b^2 - 4ac.
        return self.b**2 - 4 * self.a * self.c

    def roots(self):
        # Return the real roots as a tuple sorted from smallest to largest:
        # two roots if delta > 0, one root if delta == 0, an empty tuple if delta < 0.
        delta = self.discriminant()
        if delta < 0:
            return ()
        if delta == 0:
            return (-self.b / (2 * self.a),)
        sqrt_delta = math.sqrt(delta)
        x1 = (-self.b - sqrt_delta) / (2 * self.a)
        x2 = (-self.b + sqrt_delta) / (2 * self.a)
        return (min(x1, x2), max(x1, x2))

    def vertex(self):
        # Return the vertex of the parabola as (p, q), where p = -b / 2a and q = -delta / 4a.
        p = -self.b / (2 * self.a)
        q = -self.discriminant() / (4 * self.a)
        return (p, q)

    def opens_upwards(self):
        # The parabola opens upwards when a > 0 and downwards when a < 0.
        return self.a > 0
