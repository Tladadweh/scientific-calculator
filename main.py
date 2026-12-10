import tkinter as tk

from ui.calculator_view import CalculatorView
from ui.graph_view import GraphView


class Application:

    def __init__(self, root):
        self.root = root

        self.root.title("Scientific Calculator")
        self.root.geometry("1000x650")
        self.root.minsize(800, 550)
        self.root.configure(bg="#12151C")

        self.calculator_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )

        self.graph_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )

        self.calculator_view = CalculatorView(
            self.calculator_frame,
            self.show_graph
        )

        self.graph_view = GraphView(
            self.graph_frame,
            self.show_calculator
        )

        self.show_calculator()

    def show_calculator(self):
        self.graph_frame.pack_forget()

        self.calculator_frame.pack(
            fill="both",
            expand=True
        )

        self.calculator_view.expression_entry.focus_set()

    def show_graph(self):
        self.calculator_frame.pack_forget()

        self.graph_frame.pack(
            fill="both",
            expand=True
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()