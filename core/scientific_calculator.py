import math
from core.basic_calculator import BasicCalculator


class ScientificCalculator(BasicCalculator):

    def __init__(self):
        self.angle_mode = "degree"

    def pi(self):
        return math.pi

    def e(self):
        return math.e

    def square(self, a):
        return a ** 2

    def sqrt(self, a):
        if a < 0:
            raise ValueError("can't calculate square root of a negative number")
        return math.sqrt(a)

    def power(self, a, b):
        if abs(b) > 1000:
            raise ValueError("Exponent is too large")
        return a ** b

    def cube(self, a):
        return a ** 3

    def reciprocal(self, a):
        return self.div(1, a)

    def set_angle_mode(self, mode):
        if mode not in ("degree", "radian"):
            raise ValueError("Invalid mode")
        self.angle_mode = mode

    def _to_radian(self, a):
        if self.angle_mode == "degree":
            return math.radians(a)

        return a

    def sin(self, a):
        return math.sin(self._to_radian(a))

    def cos(self, a):
        return math.cos(self._to_radian(a))

    def tan(self, a):
        angle = self._to_radian(a)

        if round(math.cos(angle), 15) == 0:
            raise ValueError("tan is undefined for this angle")
        return math.tan(angle)

    def log(self, a):
        if a <= 0:
            raise ValueError("log requires a positive number")
        return math.log10(a)

    def ln(self, a):
        if a <= 0:
            raise ValueError("ln requires a positive number")
        return math.log(a)

    def factorial(self, a):
        if a < 0 or a % 1 != 0:
            raise ValueError("factorial requires a non-negative integer")
        if a > 1000:
            raise ValueError("Factorial input is too large")

        return math.factorial(int(a))
