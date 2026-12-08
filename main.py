import tkinter as tk
from ui.calculator_view import CalculatorView


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorView(root)
    root.mainloop()