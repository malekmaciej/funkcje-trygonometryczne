import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from fractions import Fraction

# -----------------------------
# 1. Definicja równania
# -----------------------------
x = sp.symbols("x")

# Przykład: sin(x) = 0.5

equation = 0.5 * sp.sin(2 * x + sp.pi / 3)

# equation = sp.sin(x) / 3
# -----------------------------
# 2. Rozwiązanie symboliczne
# -----------------------------
solutions = sp.solve(sp.Eq(equation, 0), x)
print("Rozwiązania symboliczne:")
for s in solutions:
    print("  ", s)

# -----------------------------
# 3. Rozwiązania numeryczne w zakresie
# -----------------------------
xmin, xmax = -2 * np.pi, 2 * np.pi
numeric_solutions = []

# Ticki standardowe co π/2
base_ticks = np.arange(-2 * np.pi, 2 * np.pi + 0.1, np.pi / 2)

# Ticki w miejscach przecięć
zero_ticks = np.array(numeric_solutions)

# Połączenie ticków
all_ticks = np.unique(np.concatenate([base_ticks, zero_ticks]))


for guess in np.linspace(xmin, xmax, 200):
    try:
        sol = sp.nsolve(equation, guess)
        sol = float(sol)
        if xmin <= sol <= xmax:
            if not any(abs(sol - s) < 1e-3 for s in numeric_solutions):
                numeric_solutions.append(sol)
    except:
        pass

numeric_solutions = sorted(numeric_solutions)
print("\nRozwiązania numeryczne w zakresie:")
for s in numeric_solutions:
    print("  ", s)

# -----------------------------
# 4. Rysowanie wykresu
# -----------------------------
xs = np.linspace(xmin, xmax, 1000)
ys = [float(equation.subs(x, val)) for val in xs]

# Maksymalna wartość funkcji
ymax = max(ys)

plt.figure(figsize=(10, 5))
ax = plt.gca()


# Formatter osi X w jednostkach π
def pi_formatter(value, tick_number):
    return format_pi(value)


def format_pi(value):
    # wartość w jednostkach π
    frac = value / np.pi

    # zamiana na ułamek z ograniczeniem mianownika
    f = Fraction(frac).limit_denominator(
        12
    )  # 12 → obsługuje 1/2, 1/3, 1/4, 1/6, 1/12 itd.

    num, den = f.numerator, f.denominator

    # przypadek 0
    if num == 0:
        return "0"

    # przypadek ±π
    if num == 1 and den == 1:
        return "π"
    if num == -1 and den == 1:
        return "−π"

    # przypadek liczby całkowitej * π
    if den == 1:
        return f"{num}π"

    # przypadek ułamka * π
    return f"{num}π/{den}"


ax.xaxis.set_major_formatter(FuncFormatter(pi_formatter))
ax.set_xticks(all_ticks)


# Rysowanie funkcji
plt.axhline(0, color="black", linewidth=1)
plt.plot(xs, ys, label=f"f(x) = {equation}")

# Przerywana linia pozioma na maksymalnej wartości
plt.axhline(ymax, color="red", linestyle="--", linewidth=1)
plt.text(xmin, ymax, f"  max = {ymax:.2f}", color="red", va="bottom")

# Zaznacz rozwiązania
for sol in numeric_solutions:
    plt.plot(sol, 0, "ro")
    plt.text(sol, 0.1, format_pi(sol), ha="center")

plt.title("Rozwiązanie równania trygonometrycznego")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()
