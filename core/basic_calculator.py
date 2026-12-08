class BasicCalculator:

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("can't divide by zero")
        return a / b

    def percentage(self, a):
        return a / 100

    def modulo(self, a, b):
        if b == 0:
            raise ZeroDivisionError("can't calculate modulo by zero")
        return a % b
