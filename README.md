# Scientific Calculator with Function Plotting

A desktop application built with Python and Tkinter for basic and scientific calculations and mathematical function plotting.

## Features

### Calculator

- Basic arithmetic, percentage, modulus, decimals and negative numbers.
- Powers, square roots, reciprocals and factorials.
- Trigonometric and logarithmic functions, with pi and e constants.
- Degree and radian modes.
- Keyboard input, calculation chaining, clear, delete and reset.
- Safe expression evaluation using Python's AST module and clear error messages.

### Function Plotting

- Plot multiple functions of `x` on a Cartesian graph with numerical scales and grid lines.
- Assign each plotted function a unique color matching its entry in the function list.
- Select and remove individual or multiple functions, or reset the entire graph.
- Zoom using the + and - buttons and pan by clicking and dragging.
- Recalculate plotted functions as the visible range changes.
- Handle undefined values and graph discontinuities.

## Technologies

Python 3, Tkinter, NumPy, Matplotlib, and the Python standard library (`math`, `ast`).

## Installation

Make sure Python 3 (with Tkinter) and Git are installed.

Clone the repository:

```bash
git clone https://github.com/Tladadweh/scientific-calculator.git
cd scientific-calculator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux and macOS:

```bash
source .venv/bin/activate
```

If your system uses `python3` instead of `python`, use `python3` to create the virtual environment.

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project directory, run:

```bash
python main.py
```

The application opens on the calculator screen. Use the Calculator and Graph buttons to switch between screens without losing your calculations or plots.

## Graph Usage

Enter a function and click **Plot**. Use `*` for multiplication and `**` for powers.

Examples: `3*x+5`, `x**2`, `sin(x)`, `cos(x)`, `tan(x)`, `sqrt(x)`, `log(x)`, `ln(x)`, `1/x`.

Trigonometric functions in the graph use radians. Use **+** and **-** to zoom and click and drag the graph to pan. Select functions in the list and click **Clear** to remove them. Click **Reset** to remove all functions and restore the default graph view.

## Project Structure

```text
scientific-calculator/
├── core/                 # Calculation and expression evaluation logic
├── ui/                   # Calculator and graph interfaces
├── screenshots/          # Application screenshots
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
├── .gitignore
└── README.md
```

## Screenshots

### Basic Calculator

![Basic calculator](screenshots/calculator_basic.png)

### Scientific Calculator

![Scientific calculator](screenshots/calculator_scientific.png)

### Function Plotting

![Multiple plotted functions](screenshots/graph_multiple.png)

[View all screenshots](screenshots/)
