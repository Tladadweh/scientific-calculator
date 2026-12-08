import tkinter as tk


class CalculatorView:

    def __init__(self, root):
        self.root = root

        self.root.title("Scientific Calculator")
        self.root.geometry("1000x650")
        self.root.minsize(800, 550)
        self.root.configure(bg="#12151C")

        self._create_navigation()

        self.expression = tk.StringVar()
        self.result = tk.StringVar(value="0")

        self._create_display()

        self._create_controls()

        self._create_keypad()

        self._create_scientific_buttons()

        self._create_standard_buttons()

    def _create_navigation(self):
        navigation_frame = tk.Frame(
            self.root,
            bg="#1C212B"
        )

        navigation_frame.pack(fill="x", padx=20, pady=15)

        self.calculator_button = tk.Button(
            navigation_frame,
            text="Calculator",
            bg="#4F46E5",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            cursor="hand2",
            width=15
        )

        self.calculator_button.pack(side="left", padx=5, pady=5)

        self.graph_button = tk.Button(
            navigation_frame,
            text="Graph",
            bg="#292E38",
            fg="white",
            font=("Segoe UI", 12),
            relief="flat",
            cursor="hand2",
            width=15
        )

        self.graph_button.pack(side="left", padx=5, pady=5)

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
        result_label = tk.Label(
            display_frame,
            textvariable=self.result,
            font=("Segoe UI", 36, "bold"),
            bg="#29263F",
            fg="white",
            anchor="e",
            padx=20,
            pady=10
        )

        result_label.pack(fill="x")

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
                    cursor="hand2"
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
            width=7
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
            width=7
        )

        self.radian_button.pack(side="left")

        # Calculator control buttons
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
                width=8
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
                    cursor="hand2"
                )

                button.grid(
                    row=row,
                    column=col,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )
