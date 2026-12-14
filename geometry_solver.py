import re
import math
import numpy as np
import matplotlib.pyplot as plt

class GeometryConstructor:
    def __init__(self):
        self.points = {}
        self.segments = []
        self.dashed = []
        self.circles = []

    def add_point(self, name, coords):
        self.points[name] = np.array(coords, dtype=float)

    def build_triangle(self, names="ABC", kind="acute"):
        A_lbl, B_lbl, C_lbl = names[0], names[1], names[2]
        if kind == "equilateral":
            B, C, A = [0.0, 0.0], [10.0, 0.0], [5.0, 5.0 * math.sqrt(3)]
        elif kind == "right":
            B, C, A = [0.0, 0.0], [10.0, 0.0], [0.0, 7.0]
        elif kind == "obtuse":
            B, C, A = [0.0, 0.0], [10.0, 0.0], [-2.5, 6.0]
        else:
            B, C, A = [0.0, 0.0], [10.0, 0.0], [3.4, 7.6]

        self.add_point(A_lbl, A)
        self.add_point(B_lbl, B)
        self.add_point(C_lbl, C)
        self.segments.extend([(A_lbl, B_lbl), (B_lbl, C_lbl), (C_lbl, A_lbl)])

    def get_triangle_metrics(self, A_lbl="A", B_lbl="B", C_lbl="C"):
        A, B, C = self.points[A_lbl], self.points[B_lbl], self.points[C_lbl]
        a = np.linalg.norm(B - C)
        b = np.linalg.norm(C - A)
        c = np.linalg.norm(A - B)
        return A, B, C, a, b, c

    def add_circumcircle(self, label="O"):
        A, B, C, _, _, _ = self.get_triangle_metrics()
        D = 2 * (A[0]*(B[1]-C[1]) + B[0]*(C[1]-A[1]) + C[0]*(A[1]-B[1]))
        ux = ((A[0]**2+A[1]**2)*(B[1]-C[1]) + (B[0]**2+B[1]**2)*(C[1]-A[1]) + (C[0]**2+C[1]**2)*(A[1]-B[1])) / D
        uy = ((A[0]**2+A[1]**2)*(C[0]-B[0]) + (B[0]**2+B[1]**2)*(A[0]-C[0]) + (C[0]**2+C[1]**2)*(B[0]-A[0])) / D
        O = np.array([ux, uy])
        R = np.linalg.norm(O - A)
        self.add_point(label, O)
        self.circles.append((O, R, "#2563eb", "Circumcircle"))

    def add_incircle(self, label="I"):
        A, B, C, a, b, c = self.get_triangle_metrics()
        I = (a * A + b * B + c * C) / (a + b + c)
        s = (a + b + c) / 2.0
        area = 0.5 * abs(np.cross(B - A, C - A))
        r = area / s
        self.add_point(label, I)
        self.circles.append((I, r, "#059669", "Incircle"))

    def add_centroid(self, label="G"):
        A, B, C, _, _, _ = self.get_triangle_metrics()
        self.add_point(label, (A + B + C) / 3.0)

    def add_orthocenter(self, label="H"):
        A, B, C, _, _, _ = self.get_triangle_metrics()
        D = 2 * (A[0]*(B[1]-C[1]) + B[0]*(C[1]-A[1]) + C[0]*(A[1]-B[1]))
        ux = ((A[0]**2+A[1]**2)*(B[1]-C[1]) + (B[0]**2+B[1]**2)*(C[1]-A[1]) + (C[0]**2+C[1]**2)*(A[1]-B[1])) / D
        uy = ((A[0]**2+A[1]**2)*(C[0]-B[0]) + (B[0]**2+B[1]**2)*(A[0]-C[0]) + (C[0]**2+C[1]**2)*(B[0]-A[0])) / D
        O = np.array([ux, uy])
        self.add_point(label, A + B + C - 2 * O)

    def add_midpoint(self, p1, p2, label):
        if p1 in self.points and p2 in self.points:
            self.add_point(label, 0.5 * (self.points[p1] + self.points[p2]))

    def add_altitude(self, vertex, p1, p2, foot_label="D"):
        if vertex in self.points and p1 in self.points and p2 in self.points:
            V, P1, P2 = self.points[vertex], self.points[p1], self.points[p2]
            line_vec = P2 - P1
            t = np.dot(V - P1, line_vec) / np.dot(line_vec, line_vec)
            self.add_point(foot_label, P1 + t * line_vec)
            self.dashed.append((vertex, foot_label))

    def add_angle_bisector(self, vertex, p1, p2, foot_label="L"):
        if vertex in self.points and p1 in self.points and p2 in self.points:
            V, P1, P2 = self.points[vertex], self.points[p1], self.points[p2]
            d1, d2 = np.linalg.norm(V - P1), np.linalg.norm(V - P2)
            foot = (d2 * P1 + d1 * P2) / (d1 + d2)
            self.add_point(foot_label, foot)
            self.dashed.append((vertex, foot_label))

    def parse_problem(self, text):
        t = text.lower()
        tri_match = re.search(r"(?:triangle\s+|let\s+)([a-z]{3})(?:\s|$|,|\.)", t)
        tri_names = tri_match.group(1).upper() if (tri_match and tri_match.group(1) not in ("wit", "and", "has", "the")) else "ABC"
        kind = "acute"
        if "equilateral" in t: kind = "equilateral"
        elif "right" in t: kind = "right"
        elif "obtuse" in t: kind = "obtuse"
        self.build_triangle(tri_names, kind)

        if "circumcircle" in t or "circumcenter" in t:
            m = re.search(r"circumcenter\s+([a-z])", t)
            self.add_circumcircle(m.group(1).upper() if m else "O")
        if "incircle" in t or "incenter" in t:
            m = re.search(r"incenter\s+([a-z])", t)
            self.add_incircle(m.group(1).upper() if m else "I")
        if "centroid" in t:
            m = re.search(r"centroid\s+([a-z])", t)
            self.add_centroid(m.group(1).upper() if m else "G")
        if "orthocenter" in t:
            m = re.search(r"orthocenter\s+([a-z])", t)
            self.add_orthocenter(m.group(1).upper() if m else "H")

        for m in re.finditer(r"midpoint\s+([a-z])\s+of\s+([a-z]{2})", t):
            self.add_midpoint(m.group(2)[0].upper(), m.group(2)[1].upper(), m.group(1).upper())
        for m in re.finditer(r"([a-z])\s+is\s+the\s+midpoint\s+of\s+([a-z]{2})", t):
            self.add_midpoint(m.group(2)[0].upper(), m.group(2)[1].upper(), m.group(1).upper())

        for m in re.finditer(r"altitude\s+([a-z])([a-z])", t):
            v, foot = m.group(1).upper(), m.group(2).upper()
            others = [ch for ch in tri_names if ch != v]
            if len(others) == 2:
                self.add_altitude(v, others[0], others[1], foot)

        for m in re.finditer(r"bisector\s+([a-z])([a-z])", t):
            v, foot = m.group(1).upper(), m.group(2).upper()
            others = [ch for ch in tri_names if ch != v]
            if len(others) == 2:
                self.add_angle_bisector(v, others[0], others[1], foot)

        if all(k in self.points for k in ("O", "G", "H")):
            self.dashed.append(("O", "H"))

    def render(self, problem_text, out_file="construction.png"):
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.set_aspect("equal")
        ax.axis("off")

        for center, radius, color, label in self.circles:
            ax.add_patch(plt.Circle(center, radius, fill=False, edgecolor=color, linewidth=1.8))

        for p1, p2 in self.segments:
            c1, c2 = self.points[p1], self.points[p2]
            ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color="#111827", linewidth=2.2)

        for p1, p2 in self.dashed:
            c1, c2 = self.points[p1], self.points[p2]
            ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color="#dc2626", linestyle="--", linewidth=1.5)

        centroid = np.mean(list(self.points.values()), axis=0)
        for name, pt in self.points.items():
            ax.scatter(pt[0], pt[1], color="#111827", s=45, zorder=5)
            direction = pt - centroid
            norm = np.linalg.norm(direction)
            offset = (direction / norm * 0.45) if norm > 1e-5 else np.array([0.3, 0.3])
            ax.text(pt[0] + offset[0], pt[1] + offset[1], f"${name}$", fontsize=14, fontweight="bold", ha="center", va="center")

        plt.title(f"Olympiad Construction:\n\"{problem_text}\"", fontsize=11, pad=14)
        ax.autoscale_view()
        ax.margins(0.15)
        plt.tight_layout()
        plt.savefig(out_file, dpi=220)
        print(f"Saved construction diagram to {out_file}!")

if __name__ == "__main__":
    print("=== Olympiad Geometry Text-to-Construction Solver ===")
    print("Default: Let ABC be an acute triangle with circumcircle, incenter I, orthocenter H, centroid G, altitude AD, bisector AL, and M is the midpoint of BC.")
    user_text = input("\nEnter geometry problem text (or press Enter for default): ").strip()
    if not user_text:
        user_text = "Let ABC be an acute triangle with circumcircle, incenter I, orthocenter H, centroid G, altitude AD, bisector AL, and M is the midpoint of BC."

    gc = GeometryConstructor()
    gc.parse_problem(user_text)
    gc.render(user_text)
