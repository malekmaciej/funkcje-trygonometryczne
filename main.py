import sys
import numpy as np
import sympy as sp
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSlider,
    QComboBox,
    QLineEdit,
)
from PyQt6.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


x = sp.symbols("x")


# -------------------------------------------------------
# Funkcja wykrywania okresu (stabilna)
# -------------------------------------------------------
def detect_period(expr, var):
    expr = sp.simplify(expr)
    terms = expr.expand().args if expr.is_Add else [expr]
    periods = []

    A = sp.Wild("A", exclude=[var])
    B = sp.Wild("B", exclude=[var])

    for t in terms:
        core = t
        if t.is_Mul:
            for arg in t.args:
                if arg.has(sp.sin, sp.cos, sp.tan):
                    core = arg
                    break

        m = core.match(sp.sin(A * var + B))
        if m and A in m and m[A] != 0:
            periods.append(2 * sp.pi / abs(m[A]))
            continue

        m = core.match(sp.cos(A * var + B))
        if m and A in m and m[A] != 0:
            periods.append(2 * sp.pi / abs(m[A]))
            continue

        m = core.match(sp.tan(A * var + B))
        if m and A in m and m[A] != 0:
            periods.append(sp.pi / abs(m[A]))
            continue

    if periods:
        return sp.simplify(sp.lcm_list(periods))
    return None


# -------------------------------------------------------
# Główne okno aplikacji
# -------------------------------------------------------
class TrigApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Interaktywny solver trygonometryczny — PyQt6")
        self.resize(900, 750)

        layout = QVBoxLayout()
        self.setLayout(layout)

        # Matplotlib canvas
        self.fig = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.fig)
        layout.addWidget(self.canvas)

        # Pole tekstowe na równanie
        self.eq_input = QLineEdit()
        self.eq_input.setPlaceholderText("Wpisz równanie, np. sin(2*x) - cos(x)")
        self.eq_input.textChanged.connect(self.update_plot)
        layout.addWidget(self.eq_input)

        # Dropdown wyboru funkcji (opcjonalne)
        self.combo = QComboBox()
        self.combo.addItems(["sin", "cos", "tan", "sin + cos"])
        self.combo.currentIndexChanged.connect(self.update_plot)
        layout.addWidget(self.combo)

        # Suwaki A, B, C
        self.sliderA = self.create_slider("A", layout)
        self.sliderB = self.create_slider("B", layout)
        self.sliderC = self.create_slider("C", layout)

        # Pole na ogólne rozwiązanie
        self.solution_label = QLabel("Ogólne rozwiązanie: —")
        layout.addWidget(self.solution_label)

        self.update_plot()

    def create_slider(self, name, parent_layout):
        box = QHBoxLayout()
        label = QLabel(f"{name}: 1.0")
        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setMinimum(-50)
        slider.setMaximum(50)
        slider.setValue(10)
        slider.valueChanged.connect(
            lambda v, l=label: self.on_slider_change(l, name, v)
        )
        slider.valueChanged.connect(self.update_plot)

        box.addWidget(label)
        box.addWidget(slider)
        parent_layout.addLayout(box)
        return slider

    def on_slider_change(self, label, name, value):
        label.setText(f"{name}: {value/10:.2f}")

    def build_expression(self):
        text = self.eq_input.text().strip()

        if text:
            try:
                return sp.sympify(text)
            except Exception:
                return None

        # Jeśli pole tekstowe puste → używamy suwaków i dropdowna
        A = self.sliderA.value() / 10
        B = self.sliderB.value() / 10
        C = self.sliderC.value() / 10
        func = self.combo.currentText()

        if func == "sin":
            return A * sp.sin(B * x + C)
        elif func == "cos":
            return A * sp.cos(B * x + C)
        elif func == "tan":
            return A * sp.tan(B * x + C)
        elif func == "sin + cos":
            return A * sp.sin(B * x) + sp.cos(C * x)

        return None

    def update_plot(self):
        expr = self.build_expression()
        if expr is None:
            return

        xmin, xmax = -2 * np.pi, 2 * np.pi

        # Rozwiązania numeryczne
        numeric = []
        for guess in np.linspace(xmin, xmax, 300):
            try:
                r = float(sp.nsolve(expr, guess))
                if xmin <= r <= xmax:
                    if not any(abs(r - n) < 1e-3 for n in numeric):
                        numeric.append(r)
            except:
                pass

        numeric = sorted(numeric)

        # Rysowanie
        self.fig.clear()
        ax = self.fig.add_subplot(111)

        xs = np.linspace(xmin, xmax, 2000)
        try:
            ys = [float(expr.subs(x, val)) for val in xs]
        except Exception:
            return

        ax.axhline(0, color="black", linewidth=1)
        ax.plot(xs, ys, label=f"f(x) = {sp.simplify(expr)}")

        for r in numeric:
            ax.plot(r, 0, "ro")

        ax.grid(True)
        ax.legend()
        self.canvas.draw()

        # Wyświetlanie ogólnego rozwiązania
        general = self.compute_general_solution(expr)
        self.solution_label.setText(f"Ogólne rozwiązanie: {general}")

    def compute_general_solution(self, expr):
        try:
            # Rozwiązania symboliczne
            sols = sp.solve(sp.Eq(expr, 0), x)

            if not sols:
                return "Brak symbolicznych rozwiązań"

            # Wykrywanie okresu
            period = detect_period(expr, x)
            k = sp.symbols("k", integer=True)

            general = []
            for s in sols:
                if period:
                    general.append(sp.simplify(s + period * k))
                else:
                    general.append(s)

            # Formatowanie do tekstu
            txt = ";   ".join([f"x = {sp.simplify(g)}" for g in general])
            return txt

        except Exception:
            return "Nie udało się obliczyć rozwiązania"


# -------------------------------------------------------
# Uruchomienie aplikacji
# -------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TrigApp()
    window.show()
    sys.exit(app.exec())
