import pytest

from quadratic_function import QuadraticFunction


class TestQuadraticFunction:
    def test_init_stores_coefficients(self):
        # Create QuadraticFunction(1, 2, 3) and check that f.a == 1, f.b == 2 and f.c == 3.
        pass

    def test_init_raises_value_error_when_a_is_zero(self):
        # QuadraticFunction(0, 2, 3) is not a quadratic function, so the constructor must raise ValueError.
        # Use "with pytest.raises(ValueError):" around the call.
        pass

    def test_value(self):
        # For f(x) = x^2 - 3x + 2 check a few points: f(0) == 2, f(1) == 0, f(3) == 2, f(-1) == 6.
        # Count the expected results by hand first - the test is the specification, not a copy of the code.
        pass

    def test_value_at_zero_is_c(self):
        # For any a, b, c the value f(0) is always equal to c. Check it, e.g. for QuadraticFunction(5, -7, 4).
        pass

    def test_value_with_float_argument(self):
        # For f(x) = x^2 check that f(0.1) is about 0.01. Floats are not exact (0.1 * 0.1 != 0.01),
        # so compare with pytest.approx: assert f.value(0.1) == pytest.approx(0.01).
        pass

    def test_discriminant(self):
        # delta = b^2 - 4ac. Check one example for each sign:
        # x^2 - 3x + 2 -> 1 (positive), x^2 - 2x + 1 -> 0 (zero), x^2 + 1 -> -4 (negative).
        pass

    def test_roots_two_roots(self):
        # When delta > 0 there are two roots. x^2 - 3x + 2 = (x - 1)(x - 2), so roots() must return (1.0, 2.0).
        pass

    def test_roots_are_sorted_when_a_is_negative(self):
        # The smaller root must always come first. For a < 0 the formula gives them in the opposite order.
        # -x^2 + 3x - 2 has the same roots as above, so roots() must still return (1.0, 2.0).
        pass

    def test_roots_one_root(self):
        # When delta == 0 there is one (double) root. x^2 - 2x + 1 = (x - 1)^2, so roots() must return (1.0,).
        # Note the comma: it is a tuple with one element, not just the number 1.0.
        pass

    def test_roots_no_real_roots(self):
        # When delta < 0 there are no real roots. For x^2 + 1 roots() must return an empty tuple ().
        pass

    def test_roots_are_zeros_of_the_function(self):
        # Every returned root x must give f(x) == 0. Take a function with "ugly" roots, e.g. x^2 - 2
        # (roots -sqrt(2) and sqrt(2)), and check value(root) == pytest.approx(0) for each root.
        pass

    def test_vertex(self):
        # The vertex is (p, q) with p = -b / 2a and q = -delta / 4a.
        # For x^2 - 4x + 3 it is (2.0, -1.0). Check also that q == f(p): the vertex lies on the parabola.
        pass

    def test_opens_upwards_when_a_is_positive(self):
        # For a > 0 (e.g. QuadraticFunction(2, 0, 0)) opens_upwards() must return True.
        pass

    def test_opens_downwards_when_a_is_negative(self):
        # For a < 0 (e.g. QuadraticFunction(-2, 0, 0)) opens_upwards() must return False.
        pass
