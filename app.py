import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QTextEdit, QPushButton, QMessageBox
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt
from geometry_solver import GeometryConstructor

DEFAULT_PROBLEM = (
    "Let ABC be an acute triangle with circumcircle, incenter I, "
    "orthocenter H, centroid G, altitude AD, bisector AL, and M is the midpoint of BC."
)

class GeometryWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Olympiad Geometry Text-to-Construction Visualizer")
        self.resize(1060, 700)
        self.setStyleSheet("""
            QMainWindow { background-color: #0f172a; }
            QLabel { color: #f8fafc; }
            QTextEdit {
                background-color: #1e293b; color: #f8fafc;
                border: 1px solid #38bdf8; border-radius: 10px;
                padding: 12px; font-size: 14px;
            }
            QPushButton#primary {
                background-color: #22c55e; color: #052e16;
                font-weight: bold; font-size: 14px;
                border-radius: 8px; padding: 10px 16px;
            }
            QPushButton#secondary {
                background-color: #334155; color: #f8fafc;
                font-size: 13px; border-radius: 8px; padding: 10px 14px;
            }
            QPushButton#preset {
                background-color: #1e293b; color: #e2e8f0;
                border: 1px solid #334155; border-radius: 8px;
                padding: 9px 12px; text-align: left; font-size: 13px;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(20)

        left = QVBoxLayout()
        left.setSpacing(12)

        title = QLabel("Olympiad Geometry Solver")
        title.setFont(QFont("Helvetica", 20, QFont.Weight.Bold))
        title.setStyleSheet("color: #38bdf8;")
        left.addWidget(title)

        sub = QLabel("Type or paste a Euclidean geometry problem below:")
        sub.setStyleSheet("color: #94a3b8; font-size: 13px;")
        left.addWidget(sub)

        self.editor = QTextEdit()
        self.editor.setPlainText(DEFAULT_PROBLEM)
        self.editor.setFixedHeight(160)
        left.addWidget(self.editor)

        btn_row = QHBoxLayout()
        run_btn = QPushButton("Construct Diagram")
        run_btn.setObjectName("primary")
        run_btn.clicked.connect(self.construct)
        btn_row.addWidget(run_btn)

        clear_btn = QPushButton("Clear")
        clear_btn.setObjectName("secondary")
        clear_btn.clicked.connect(self.editor.clear)
        btn_row.addWidget(clear_btn)
        left.addLayout(btn_row)

        preset_hdr = QLabel("Quick Olympiad Presets:")
        preset_hdr.setStyleSheet("color: #94a3b8; font-weight: bold; margin-top: 8px;")
        left.addWidget(preset_hdr)

        presets = [
            ("Euler Line (O, G, H) + Incircle + Altitude", DEFAULT_PROBLEM),
            ("Obtuse Triangle & Exterior Orthocenter", "Let ABC be an obtuse triangle with circumcircle, orthocenter H, centroid G, and M is the midpoint of BC."),
            ("Right Triangle + Incircle + Bisector", "Let ABC be a right triangle with circumcircle, incenter I, altitude AD, and bisector AL."),
            ("Custom Vertices (Triangle PQR)", "Let PQR be an acute triangle with circumcircle, incenter I, orthocenter H, altitude PD, and M is the midpoint of QR.")
        ]
        for label_txt, prompt in presets:
            b = QPushButton(label_txt)
            b.setObjectName("preset")
            b.clicked.connect(lambda _, p=prompt: self.load_preset(p))
            left.addWidget(b)

        left.addStretch()
        main_layout.addLayout(left, 4)

        self.canvas = QLabel()
        self.canvas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.canvas.setStyleSheet("background-color: #ffffff; border-radius: 14px; padding: 12px;")
        self.canvas.setMinimumSize(580, 580)
        main_layout.addWidget(self.canvas, 6)

        self.construct()

    def load_preset(self, prompt):
        self.editor.setPlainText(prompt)
        self.construct()

    def construct(self):
        text = self.editor.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "Empty Input", "Please enter or paste a geometry problem!")
            return
        try:
            gc = GeometryConstructor()
            gc.parse_problem(text)
            gc.render(text, out_file="construction.png")
            pix = QPixmap("construction.png").scaled(
                560, 560, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
            )
            self.canvas.setPixmap(pix)
        except Exception as e:
            QMessageBox.critical(self, "Parse Error", f"Could not construct diagram:\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = GeometryWindow()
    win.show()
    sys.exit(app.exec())
