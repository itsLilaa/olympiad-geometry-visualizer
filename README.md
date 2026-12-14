# Olympiad Geometry Text-to-Construction Visualizer

A native macOS desktop application built with Python, PyQt6, NumPy, and Matplotlib that parses plain-English Euclidean geometry problem statements and constructs exact, scaled Olympiad diagrams automatically.

![Sample Olympiad Construction](construction.png)

## Key Engineering Features
1. **Natural Language Geometry Parser:** Extracts triangle types (`acute`, `right`, `obtuse`, `equilateral`), custom vertex labels (`ABC`, `PQR`), classical triangle centers (`O`, `I`, `G`, `H`), altitudes, angle bisectors, and segment midpoints directly from English problem text.
2. **Exact Euclidean Coordinate Solver:** Computes exact 2D coordinates from scratch using barycentric/trilinear formulas and vector projections without relying on external CAD or LLM APIs.
3. **Native PyQt6 Desktop Interface:** Provides an interactive editor with preset Olympiad configurations, automatic Euler-line detection (`O, G, H`), and high-resolution diagram export (`construction.png`).

## Setup & Run
* Install dependencies: `pip install -r requirements.txt`
* Launch GUI app: `python3 app.py`
