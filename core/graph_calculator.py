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

        return self._handle_discontinuities(expression, x_values, y_values)

    def _handle_discontinuities(self, expression, x_values, y_values):
        differences = np.abs(np.diff(y_values))
        valid_differences = differences[np.isfinite(differences)]

        if len(valid_differences) == 0:
            return x_values, y_values

        typical_difference = np.median(valid_differences)
        threshold = typical_difference * 100

        new_x = []
        new_y = []

        for i in range(len(x_values) - 1):
            new_x.append(x_values[i])
            new_y.append(y_values[i])

            if (
                    differences[i] > threshold
                    and y_values[i] * y_values[i + 1] < 0
            ):
                left = x_values[i]
                right = x_values[i + 1]

                extra_x = np.linspace(left, right, 51)[1:-1]

                previous_y = y_values[i]

                for x in extra_x:
                    try:
                        y = float(
                            self.evaluator.evaluate(expression, x=float(x))
                        )
                    except (ValueError, ZeroDivisionError, OverflowError):
                        y = np.nan

                    if previous_y * y < 0 and abs(y - previous_y) > threshold:
                        new_x.append(x)
                        new_y.append(np.nan)

                    new_x.append(x)
                    new_y.append(y)

                    previous_y = y

                if (
                        previous_y * y_values[i + 1] < 0
                        and abs(y_values[i + 1] - previous_y) > threshold
                ):
                    new_x.append(right)
                    new_y.append(np.nan)

        new_x.append(x_values[-1])
        new_y.append(y_values[-1])

        return np.array(new_x), np.array(new_y)