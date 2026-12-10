import numpy as np
from core.evaluator import ExpressionEvaluator


class GraphCalculator:

    def __init__(self):
        self.evaluator = ExpressionEvaluator()
        self.evaluator.set_angle_mode("radian")

    def generate_x_values(self, x_min=-10, x_max=10, points=500):
        if x_min >= x_max:
            raise ValueError("Minimum X must be less than maximum X")

        if points < 2:
            raise ValueError("At least two points are required")

        return np.linspace(x_min, x_max, points)

    def calculate_y_values(self, expression, x_values):
        y_values = []

        for x in x_values:
            try:
                y = self.evaluator.evaluate(expression, x=float(x))
                y_values.append(float(y))

            except (ValueError, ZeroDivisionError, OverflowError):
                y_values.append(np.nan)

        y_values = np.array(y_values)

        if not np.any(np.isfinite(y_values)):
            raise ValueError("No valid points to plot")

        return self._handle_discontinuities(y_values)

    def _handle_discontinuities(self, y_values):
        differences = np.abs(np.diff(y_values))

        valid_differences = differences[np.isfinite(differences)]

        if len(valid_differences) == 0:
            return y_values

        typical_difference = np.median(valid_differences)

        if typical_difference == 0:
            return y_values

        threshold = typical_difference * 100

        for i in range(len(differences)):
            if differences[i] > threshold:
                if y_values[i] * y_values[i + 1] < 0:
                    y_values[i + 1] = np.nan

        return y_values
