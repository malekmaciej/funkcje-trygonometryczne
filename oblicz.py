import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. Definicja równania
# -----------------------------
x = sp.symbols("x")

# Przykład: sin(x) = 0.5
equation = sp.sin(x) * sp.cos(x) - 0.3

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

plt.figure(figsize=(10, 5))
plt.axhline(0, color="black", linewidth=1)
plt.plot(xs, ys, label="f(x) = sin(x) - 0.5")

# Zaznacz rozwiązania
for sol in numeric_solutions:
    plt.plot(sol, 0, "ro")
    plt.text(sol, 0.1, f"{sol:.2f}", ha="center")

plt.title("Rozwiązanie równania trygonometrycznego")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()
