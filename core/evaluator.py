import ast
import math
from core.scientific_calculator import ScientificCalculator


class ExpressionEvaluator:

    def __init__(self):
        self.calculator = ScientificCalculator()

        # Supported scientific functions
        self.functions = {
            "square": self.calculator.square,
            "sqrt": self.calculator.sqrt,
            "cube": self.calculator.cube,
            "power": self.calculator.power,
            "reciprocal": self.calculator.reciprocal,
            "sin": self.calculator.sin,
            "cos": self.calculator.cos,
            "tan": self.calculator.tan,
            "log": self.calculator.log,
            "ln": self.calculator.ln,
            "factorial": self.calculator.factorial,
            "percentage": self.calculator.percentage
        }

        self.x = None

    # Change angle mode
    def set_angle_mode(self, mode):
        self.calculator.set_angle_mode(mode)

    # Validate and parse the expression
    def evaluate(self, expression, x=None):
        expression = expression.strip()
        self.x = x

        if not expression:
            raise ValueError("Expression cannot be empty")

        if len(expression) > 500:
            raise ValueError("Expression is too long")

        try:
            tree = ast.parse(expression, mode="eval")
            return self._evaluate_node(tree.body)

        except SyntaxError:
            raise ValueError("Invalid expression syntax")

        except TypeError:
            raise ValueError("Invalid function arguments")

        except OverflowError:
            raise ValueError("Number is too large")

        except RecursionError:
            raise ValueError("Expression is too complex")

    # Validate intermediate and final results
    def _evaluate_node(self, node):
        result = self._process_node(node)

        if type(result) not in (int, float):
            raise ValueError("Invalid result")

        if isinstance(result, float) and not math.isfinite(result):
            raise ValueError("Result must be finite")

        if isinstance(result, int) and result.bit_length() > 10000:
            raise ValueError("Number is too large")

        return result

    # Process AST nodes recursively
    def _process_node(self, node):

        # Numeric constants
        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value

        # Basic arithmetic and power operations
        if isinstance(node, ast.BinOp):
            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)

            if isinstance(node.op, ast.Add):
                return self.calculator.add(left, right)

            elif isinstance(node.op, ast.Sub):
                return self.calculator.sub(left, right)

            elif isinstance(node.op, ast.Mult):
                return self.calculator.mul(left, right)

            elif isinstance(node.op, ast.Div):
                return self.calculator.div(left, right)

            elif isinstance(node.op, ast.Mod):
                return self.calculator.modulo(left, right)

            elif isinstance(node.op, ast.Pow):
                return self.calculator.power(left, right)

        # Unary operations
        if isinstance(node, ast.UnaryOp):
            operand = self._evaluate_node(node.operand)

            if isinstance(node.op, ast.USub):
                return -operand

            elif isinstance(node.op, ast.UAdd):
                return operand

        # Scientific function calls
        if isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function")

            name = node.func.id

            if name not in self.functions:
                raise ValueError("Unsupported function")

            if node.keywords:
                raise ValueError("Invalid function arguments")

            args = []

            for arg in node.args:
                args.append(self._evaluate_node(arg))

            return self.functions[name](*args)

        # Mathematical constants
        if isinstance(node, ast.Name):

            if node.id == "pi":
                return self.calculator.pi()

            elif node.id == "e":
                return self.calculator.e()

            elif node.id == "x" and self.x is not None:
                return self.x

            raise ValueError("Unsupported constant")

        # Reject unsupported nodes
        raise ValueError("Invalid expression")
