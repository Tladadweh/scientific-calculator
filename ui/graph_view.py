import tkinter as tk
import random
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.graph_calculator import GraphCalculator


class GraphView:

    def __init__(self, root, show_calculator):
        self.root = root
        self.show_calculator = show_calculator
        self.graph_calculator = GraphCalculator()
        self.plotted_functions = []
        self.colors = [
            "#818CF8",
            "#4ADE80",
            "#FB923C",
            "#F472B6",
            "#38BDF8"
        ]

        self._create_navigation()
        self._create_layout()

        self.placeholder = "e.g. 3*x+5"

        self._create_controls()
        self._create_graph()

        self.is_panning = False
        self.max_boundary = 100
        self.min_range = 1
        self.graph_points = 2000

        self.functions_listbox.bind(
            "<Escape>",
            lambda event: self.functions_listbox.selection_clear(0, tk.END)
        )

    def _create_navigation(self):
        nav_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )
        nav_frame.pack(fill="x", padx=20, pady=15)

        self.calculator_tab = tk.Button(
            nav_frame,
            text="Calculator",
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
            command=self.show_calculator
        )
        self.calculator_tab.pack(side="left", padx=(0, 8))

        self.graph_tab = tk.Button(
            nav_frame,
            text="Graph",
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
        self.graph_tab.pack(side="left")

    def _create_layout(self):
        content_frame = tk.Frame(
            self.root,
            bg="#12151C"
        )

        content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 15)
        )

        content_frame.columnconfigure(0, weight=1, uniform="layout")
        content_frame.columnconfigure(1, weight=4, uniform="layout")
        content_frame.rowconfigure(0, weight=1)

        self.controls_frame = tk.Frame(
            content_frame,
            bg="#1C212B"
        )

        self.controls_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 5)
        )

        self.graph_frame = tk.Frame(
            content_frame,
            bg="#1C212B"
        )

        self.graph_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(5, 0)
        )

    def _create_controls(self):
        tk.Label(
            self.controls_frame,
            text="Graph Controls",
            font=("Segoe UI", 14, "bold"),
            bg="#1C212B",
            fg="#A5B4FC"
        ).pack(anchor="w", padx=15, pady=15)

        tk.Label(
            self.controls_frame,
            text="Function Input",
            font=("Segoe UI", 11),
            bg="#1C212B",
            fg="white"
        ).pack(anchor="w", padx=15)

        self.function_entry = tk.Entry(
            self.controls_frame,
            font=("Segoe UI", 13),
            bg="#292E38",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

        self.function_entry.pack(
            fill="x",
            padx=15,
            pady=(5, 10),
            ipady=8
        )

        self._show_placeholder()

        self.function_entry.bind(
            "<FocusIn>",
            self._hide_placeholder
        )

        self.function_entry.bind(
            "<FocusOut>",
            self._show_placeholder
        )

        self.function_entry.bind(
            "<Return>",
            lambda event: self._plot_function()
        )

        self.function_entry.bind(
            "<KP_Enter>",
            lambda event: self._plot_function()
        )

        tk.Button(
            self.controls_frame,
            text="Plot",
            font=("Segoe UI", 12, "bold"),
            bg="#4F46E5",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self._plot_function
        ).pack(fill="x", padx=15, ipady=5)

        self.error_label = tk.Label(
            self.controls_frame,
            text="",
            font=("Segoe UI", 10),
            bg="#1C212B",
            fg="#F87171",
            wraplength=150
        )

        self.error_label.pack(
            fill="x",
            padx=15,
            pady=(5, 0)
        )

        self._create_functions_list()
        self._create_action_buttons()

    def _create_functions_list(self):
        tk.Label(
            self.controls_frame,
            text="Plotted Functions",
            font=("Segoe UI", 12, "bold"),
            bg="#1C212B",
            fg="#A5B4FC"
        ).pack(anchor="w", padx=15, pady=(20, 10))

        self.functions_listbox = tk.Listbox(
            self.controls_frame,
            font=("Segoe UI", 12),
            bg="#12151C",
            fg="white",
            selectbackground="#343847",
            selectforeground="white",
            relief="flat",
            highlightthickness=0,
            selectmode=tk.MULTIPLE,
            exportselection=False,
            height=6
        )

        self.functions_listbox.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 10)
        )

    def _create_action_buttons(self):
        actions_frame = tk.Frame(
            self.controls_frame,
            bg="#1C212B"
        )

        actions_frame.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        actions = {
            "Clear": self._clear_function,
            "Reset": self._reset_graph
        }

        for text in ("Clear", "Reset"):
            tk.Button(
                actions_frame,
                text=text,
                font=("Segoe UI", 11),
                bg="#292E38",
                fg="white",
                relief="flat",
                cursor="hand2",
                command=actions[text]
            ).pack(
                side="left",
                fill="x",
                expand=True,
                padx=3,
                ipady=4
            )

    def _create_graph(self):
        header_frame = tk.Frame(
            self.graph_frame,
            bg="#1C212B"
        )

        header_frame.pack(
            fill="x",
            padx=15,
            pady=(15, 5)
        )

        tk.Label(
            header_frame,
            text="Function Plot",
            font=("Segoe UI", 14, "bold"),
            bg="#1C212B",
            fg="#A5B4FC"
        ).pack(side="left")

        tk.Button(
            header_frame,
            text="+",
            font=("Segoe UI", 14, "bold"),
            bg="#292E38",
            fg="white",
            relief="flat",
            width=3,
            cursor="hand2",
            command=lambda: self._zoom(0.8)
        ).pack(side="right", padx=(5, 0))

        tk.Button(
            header_frame,
            text="-",
            font=("Segoe UI", 14, "bold"),
            bg="#292E38",
            fg="white",
            relief="flat",
            width=3,
            cursor="hand2",
            command=lambda: self._zoom(1.25)
        ).pack(side="right")

        self.figure = Figure(
            figsize=(6, 5),
            dpi=100,
            facecolor="#1C212B"
        )

        self.axes = self.figure.add_subplot(111)

        self.figure.subplots_adjust(
            left=0.10,
            right=0.97,
            top=0.96,
            bottom=0.10
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=self.graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self._configure_axes()
        self.canvas.draw()

        self.canvas.mpl_connect(
            "button_press_event",
            self._start_pan
        )

        self.canvas.mpl_connect(
            "motion_notify_event",
            self._pan
        )

        self.canvas.mpl_connect(
            "button_release_event",
            self._stop_pan
        )

    def _configure_axes(self):
        self.axes.set_facecolor("#12151C")

        self.axes.set_xlim(-10, 10)
        self.axes.set_ylim(-10, 10)

        self.axes.set_xlabel("X", color="#CBD5E1")
        self.axes.set_ylabel("Y", color="#CBD5E1")

        self.axes.tick_params(colors="#CBD5E1")

        for spine in self.axes.spines.values():
            spine.set_color("#343847")

        self.axes.axhline(0, color="#94A3B8", linewidth=1)
        self.axes.axvline(0, color="#94A3B8", linewidth=1)

        self.axes.grid(True, color="#343847", linewidth=0.5)

    def _get_next_color(self):
        used_colors = [
            line.get_color()
            for expression, line in self.plotted_functions
        ]

        for color in self.colors:
            if color not in used_colors:
                return color

        while True:
            red = random.randint(80, 255)
            green = random.randint(80, 255)
            blue = random.randint(80, 255)

            color = f"#{red:02X}{green:02X}{blue:02X}"

            if color not in used_colors:
                return color

    def _plot_function(self):
        expression = self.function_entry.get().strip()

        self.error_label.config(text="")

        if not expression or expression == self.placeholder:
            self.error_label.config(text="Enter a function")
            return

        try:
            x_min, x_max = self.axes.get_xlim()

            x_values = self.graph_calculator.generate_x_values(
                x_min,
                x_max,
                self.graph_points
            )

            x_values,y_values = self.graph_calculator.calculate_y_values(
                expression,
                x_values
            )

            color = self._get_next_color()

            line, = self.axes.plot(
                x_values,
                y_values,
                color=color,
                linewidth=2
            )

            self.plotted_functions.append((expression, line))

            self.functions_listbox.insert(tk.END, expression)

            index = self.functions_listbox.size() - 1

            self.functions_listbox.itemconfig(
                index,
                fg=color,
                selectforeground=color
            )

            self.canvas.draw()

            self.function_entry.delete(0, tk.END)
            self.function_entry.focus_set()

        except ValueError as error:
            self.error_label.config(text=str(error))

    def _clear_function(self):
        selected = self.functions_listbox.curselection()

        if not selected:
            return

        for index in reversed(selected):
            expression, line = self.plotted_functions[index]

            line.remove()

            self.plotted_functions.pop(index)
            self.functions_listbox.delete(index)

        self.canvas.draw()

    def _reset_graph(self):
        self.plotted_functions.clear()

        self.functions_listbox.delete(0, tk.END)

        self.function_entry.delete(0, tk.END)

        self.axes.clear()

        self._configure_axes()

        self.canvas.draw()

        self.function_entry.focus_set()

        self.error_label.config(text="")

    def _show_placeholder(self, event=None):
        if not self.function_entry.get():
            self.function_entry.insert(0, self.placeholder)
            self.function_entry.config(fg="#94A3B8")

    def _hide_placeholder(self, event=None):
        if self.function_entry.get() == self.placeholder:
            self.function_entry.delete(0, tk.END)
            self.function_entry.config(fg="white")

    def _zoom(self, scale):
        x_min, x_max = self.axes.get_xlim()
        y_min, y_max = self.axes.get_ylim()

        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2

        x_range = (x_max - x_min) * scale
        y_range = (y_max - y_min) * scale

        if x_range < self.min_range or y_range < self.min_range:
            return

        x_limits = self._limit_range(
            x_center - x_range / 2,
            x_center + x_range / 2
        )

        y_limits = self._limit_range(
            y_center - y_range / 2,
            y_center + y_range / 2
        )

        self.axes.set_xlim(*x_limits)
        self.axes.set_ylim(*y_limits)

        self._update_plotted_functions()

    def _start_pan(self, event):
        if event.inaxes == self.axes and event.button == 1:
            self.is_panning = True
            self.axes.start_pan(event.x, event.y, 1)

    def _pan(self, event):
        if self.is_panning:
            self.axes.drag_pan(1, None, event.x, event.y)

            self.axes.set_xlim(
                *self._limit_range(*self.axes.get_xlim())
            )

            self.axes.set_ylim(
                *self._limit_range(*self.axes.get_ylim())
            )

            self.canvas.draw_idle()

    def _stop_pan(self, event):
        if self.is_panning:
            self.axes.end_pan()
            self.is_panning = False
            self._update_plotted_functions()

    def _update_plotted_functions(self):
        x_min, x_max = self.axes.get_xlim()

        x_values = self.graph_calculator.generate_x_values(
            x_min,
            x_max,
            self.graph_points
        )

        for expression, line in self.plotted_functions:
            try:
                new_x, new_y = self.graph_calculator.calculate_y_values(
                    expression,
                    x_values
                )

                line.set_data(new_x, new_y)

            except ValueError:
                line.set_data([], [])

        self.canvas.draw_idle()

    def _limit_range(self, minimum, maximum):
        boundary = self.max_boundary
        current_range = maximum - minimum

        if current_range >= boundary * 2:
            return -boundary, boundary

        if minimum < -boundary:
            minimum = -boundary
            maximum = minimum + current_range

        if maximum > boundary:
            maximum = boundary
            minimum = maximum - current_range

        return minimum, maximum
