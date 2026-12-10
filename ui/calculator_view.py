import tkinter as tk
from decimal import Decimal
from core.evaluator import ExpressionEvaluator


class CalculatorView:

    def __init__(self, root, show_graph):
        self.root = root
        self.show_graph = show_graph

        self.last_result = None
        self.just_calculated = False

        self.evaluator = ExpressionEvaluator()

        self._create_navigation()

        self.expression = tk.StringVar()
        self.result = tk.StringVar(value="0")

        self._create_display()

        self._create_controls()

        self._create_keypad()

        self._create_scientific_buttons()

        self._create_standard_buttons()

        self._bind_keyboard_events()
        self.expression_entry.focus_set()

    def _create_navigation(self):
        nav_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )
        nav_frame.pack(fill="x", padx=20, pady=15)

        self.calculator_tab = tk.Button(
            nav_frame,
            text="Calculator",
            font=("Segoe UI", 12, "bold"),
            bg="#5B4CF0",
            fg="white",
            activebackground="#5B4CF0",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=30,
            pady=10,
            cursor="hand2"
        )
        self.calculator_tab.pack(side="left", padx=(0, 8))

        self.graph_tab = tk.Button(
            nav_frame,
            text="Graph",
            font=("Segoe UI", 12),
            bg="#2A3140",
            fg="white",
            activebackground="#3A4255",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=30,
            pady=10,
            cursor="hand2",
            command=self.show_graph
        )
        self.graph_tab.pack(side="left")

    def _create_display(self):

        display_frame = tk.Frame(
            self.root,
            bg="#1C212B",
            highlightbackground="#343847",
            highlightthickness=1
        )

        display_frame.pack(fill="x", padx=20, pady=5)

        # Expression input
        self.expression_entry = tk.Entry(
            display_frame,
            textvariable=self.expression,
            font=("Segoe UI", 22),
            bg="#1C212B",
            fg="#CBD5E1",
            insertbackground="white",
            relief="flat",
            justify="right"
        )

        self.expression_entry.pack(
            fill="x",
            padx=20,
            pady=10,
            ipady=8
        )

        # Result display
        result_frame = tk.Frame(
            display_frame,
            bg="#29263F",
            height=90
        )
        result_frame.pack(fill="x")
        result_frame.pack_propagate(False)

        self.result_label = tk.Label(
            result_frame,
            textvariable=self.result,
            font=("Segoe UI", 36, "bold"),
            bg="#29263F",
            fg="white",
            anchor="e",
            padx=20,
            pady=10
        )
        self.result_label.pack(fill="both", expand=True)

    def _create_keypad(self):
        keypad_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )

        keypad_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        keypad_frame.columnconfigure(0, weight=1)
        keypad_frame.columnconfigure(1, weight=1)
        keypad_frame.rowconfigure(0, weight=1)

        # Scientific section
        self.scientific_frame = tk.Frame(
            keypad_frame,
            bg="#1C212B"
        )

        self.scientific_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 5)
        )

        # Standard section
        self.standard_frame = tk.Frame(
            keypad_frame,
            bg="#1C212B"
        )

        self.standard_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(5, 0)
        )

        # Section titles
        tk.Label(
            self.scientific_frame,
            text="Scientific",
            font=("Segoe UI", 14, "bold"),
            bg="#1C212B",
            fg="#A5B4FC"
        ).pack(anchor="w", padx=15, pady=10)

        tk.Label(
            self.standard_frame,
            text="Standard",
            font=("Segoe UI", 14, "bold"),
            bg="#1C212B",
            fg="#A5B4FC"
        ).pack(anchor="w", padx=15, pady=10)

    def _create_scientific_buttons(self):

        buttons_frame = tk.Frame(
            self.scientific_frame,
            bg="#1C212B"
        )

        buttons_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        # Scientific buttons layout
        buttons = [
            ["π", "e", "mod"],
            ["sin", "cos", "tan"],
            ["sqrt", "log", "ln"],
            ["x²", "x³", "xʸ"],
            ["1/x", "x!", "%"],
            ["(", ")", "±"]
        ]
        # Configure rows and columns
        for row in range(len(buttons)):
            buttons_frame.rowconfigure(row, weight=1)

        for col in range(3):
            buttons_frame.columnconfigure(col, weight=1)

        # Create scientific buttons
        for row, button_row in enumerate(buttons):
            for col, text in enumerate(button_row):

                # Constants have a different color
                if text in ("π", "e"):
                    button_bg = "#4F46E5"
                    active_bg = "#6366F1"
                else:
                    button_bg = "#292E38"
                    active_bg = "#3B4252"

                button = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Segoe UI", 14),
                    bg=button_bg,
                    fg="white",
                    activebackground=active_bg,
                    activeforeground="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda t=text: self._handle_scientific_button(t)

                )

                button.grid(
                    row=row,
                    column=col,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

    def _create_controls(self):

        controls_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )

        controls_frame.pack(
            fill="x",
            padx=20,
            pady=(10, 0)
        )

        # Angle mode buttons
        self.degree_button = tk.Button(
            controls_frame,
            text="DEG",
            font=("Segoe UI", 12),
            bg="#4F46E5",
            fg="white",
            relief="flat",
            cursor="hand2",
            width=7,
            command=lambda: self._set_angle_mode("degree")
        )

        self.degree_button.pack(side="left", padx=(0, 5))

        self.radian_button = tk.Button(
            controls_frame,
            text="RAD",
            font=("Segoe UI", 12),
            bg="#292E38",
            fg="white",
            relief="flat",
            cursor="hand2",
            width=7,
            command=lambda: self._set_angle_mode("radian")
        )

        self.radian_button.pack(side="left")

        # Calculator control buttons
        actions = {
            "Clear": self._clear,
            "Delete": self._delete,
            "Reset": self._reset
        }

        for text in ("Reset", "Delete", "Clear"):
            button = tk.Button(
                controls_frame,
                text=text,
                font=("Segoe UI", 12),
                bg="#292E38",
                fg="white",
                activebackground="#3B4252",
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                width=8,
                command=actions[text]
            )

            button.pack(side="right", padx=4)

    def _create_standard_buttons(self):

        buttons_frame = tk.Frame(
            self.standard_frame,
            bg="#1C212B"
        )

        buttons_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        # Standard buttons layout
        buttons = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["0", ".", "=", "+"]
        ]

        # Configure rows and columns
        for row in range(len(buttons)):
            buttons_frame.rowconfigure(row, weight=1)

        for col in range(4):
            buttons_frame.columnconfigure(col, weight=1)

        # Create standard buttons
        for row, button_row in enumerate(buttons):
            for col, text in enumerate(button_row):

                if text == "=":
                    button_bg = "#4F46E5"
                    active_bg = "#6366F1"

                elif text in ("÷", "×", "−", "+"):
                    button_bg = "#37305C"
                    active_bg = "#4C427A"

                else:
                    button_bg = "#292E38"
                    active_bg = "#3B4252"

                button = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Segoe UI", 14),
                    bg=button_bg,
                    fg="white",
                    activebackground=active_bg,
                    activeforeground="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda t=text: self._handle_standard_button(t)
                )

                button.grid(
                    row=row,
                    column=col,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

    def _insert_text(self, text):

        operators = (
            "+", "-", "*", "/", " mod ", "**"
        )

        if self.just_calculated:

            if text in operators or text in ("**2", "**3"):
                if self.last_result < 0:
                    self.expression.set(f"({self.last_result})")
                else:
                    self.expression.set(str(self.last_result))
            else:
                self.expression.set("")

            self.expression_entry.icursor(tk.END)
            self.just_calculated = False

        position = self.expression_entry.index(tk.INSERT)
        expression = self.expression.get()
        before_cursor = expression[:position]

        if text in operators:
            for operator in (" mod ", "**", "+", "-", "*", "/"):

                if before_cursor.endswith(operator):

                    # Allow power operator from keyboard
                    if operator == "*" and text == "*":
                        break

                    # Preserve unary signs
                    prefix = before_cursor[:-len(operator)]

                    if operator in ("+", "-") and (
                            not prefix or prefix.endswith(
                        ("(", "+", "-", "*", "/", " mod ")
                    )
                    ):
                        break

                    self.expression_entry.delete(
                        position - len(operator),
                        position
                    )

                    break

        self.expression_entry.insert(tk.INSERT, text)
        self.expression_entry.focus_set()

    def _handle_standard_button(self, text):

        operators = {
            "÷": "/",
            "×": "*",
            "−": "-"
        }

        if text == "=":
            self._calculate()
            return

        value = operators.get(text, text)

        self._insert_text(value)

    def _handle_scientific_button(self, text):

        functions = {
            "π": "pi",
            "sin": "sin(",
            "cos": "cos(",
            "tan": "tan(",
            "sqrt": "sqrt(",
            "log": "log(",
            "ln": "ln(",
            "x²": "**2",
            "x³": "**3",
            "xʸ": "**",
            "1/x": "reciprocal(",
            "x!": "factorial(",
            "%": "percentage(",
            "mod": " mod ",
            "±": "-("
        }

        value = functions.get(text, text)

        self._insert_text(value)

    def _calculate(self):
        expression = self.expression.get().replace("mod", "%")
        try:
            result = self.evaluator.evaluate(expression)

            self.last_result = result
            self.just_calculated = True

            self.result.set(self._format_result(result))
            self.result_label.configure(fg="white", font=("Segoe UI", 36, "bold"))

        except (ValueError, ZeroDivisionError) as error:
            self.last_result = None
            self.just_calculated = False

            self.result.set(str(error))
            self.result_label.configure(fg="#F87171", font=("Segoe UI", 18, "bold"))

    def _clear(self):
        self.expression.set("")
        self.just_calculated = self.last_result is not None
        self.expression_entry.focus_set()

    def _delete(self):
        position = self.expression_entry.index(tk.INSERT)

        if position > 0:
            self.just_calculated = False
            self.expression_entry.delete(position - 1)

        self.expression_entry.focus_set()

    def _reset(self):
        self.last_result = None
        self._clear()
        self.result.set("0")
        self.result_label.configure(fg="white", font=("Segoe UI", 36, "bold"))

    def _set_angle_mode(self, mode):
        self.evaluator.set_angle_mode(mode)

        if mode == "degree":
            self.degree_button.configure(bg="#4F46E5")
            self.radian_button.configure(bg="#292E38")

        else:
            self.degree_button.configure(bg="#292E38")
            self.radian_button.configure(bg="#4F46E5")

        self.expression_entry.focus_set()

    def _filter_keyboard_input(self, event):

        allowed_keys = (
            "BackSpace", "Delete", "Left", "Right",
            "Tab", "Return", "KP_Enter", "Escape"
        )

        allowed_chars = "0123456789+-*/%.()"

        if event.keysym in allowed_keys:
            if event.keysym in ("BackSpace", "Delete"):
                self.just_calculated = False

            return

        if event.char == "%":
            self._handle_scientific_button("%")
            return "break"

        if event.char and event.char in allowed_chars:
            self._insert_text(event.char)
            return "break"

        return "break"

    def _bind_keyboard_events(self):

        self.expression_entry.bind(
            "<KeyPress>",
            self._filter_keyboard_input
        )

        self.expression_entry.bind("<Return>",lambda event: self._calculate())

        self.expression_entry.bind("<KP_Enter>",lambda event: self._calculate())

        self.expression_entry.bind("<Escape>",lambda event: self._clear())

    def _format_result(self, result):
        if isinstance(result, float):
            return format(result, ".12g")

        if isinstance(result, int) and len(str(abs(result))) > 12:
            return format(Decimal(result), ".11e")

        return str(result)
