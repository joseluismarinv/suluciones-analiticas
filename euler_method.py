"""
Solución de Ecuación Diferencial Separable
==========================================
Ecuación: dy/dt = -2y,  y(0) = 1
Solución exacta: y(t) = e^(-2t)

Método de Euler con h = 0.2 en t ∈ [0, 1]
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyArrowPatch


# ─────────────────────────────────────────
# 1. DEFINICIÓN DEL PROBLEMA
# ─────────────────────────────────────────

def f(t, y):
    """Función f(t, y) = dy/dt = -2y"""
    return -2 * y


def exact_solution(t):
    """Solución analítica: y(t) = e^(-2t)"""
    return np.exp(-2 * t)


# ─────────────────────────────────────────
# 2. SOLUCIÓN ANALÍTICA (separación de variables)
# ─────────────────────────────────────────

def print_analytical_solution():
    print("=" * 60)
    print("  SOLUCIÓN ANALÍTICA — Separación de Variables")
    print("=" * 60)
    print()
    print("  Ecuación:     dy/dt = -2y,   y(0) = 1")
    print()
    print("  Paso 1 — Separar variables:")
    print("           dy / y = -2 dt")
    print()
    print("  Paso 2 — Integrar ambos lados:")
    print("           ∫ dy/y = ∫ -2 dt")
    print("           ln|y| = -2t + C")
    print()
    print("  Paso 3 — Despejar y:")
    print("           y = e^(C) · e^(-2t)  =  A · e^(-2t)")
    print()
    print("  Paso 4 — Aplicar condición inicial y(0) = 1:")
    print("           1 = A · e^(0)  →  A = 1")
    print()
    print("  Solución exacta:  y(t) = e^(-2t)")
    print()


# ─────────────────────────────────────────
# 3. MÉTODO DE EULER
# ─────────────────────────────────────────

def euler_method(f, t0, y0, h, t_end):
    """
    Aplica el Método de Euler explícito.

    Parámetros
    ----------
    f      : función f(t, y)
    t0     : tiempo inicial
    y0     : valor inicial y(t0)
    h      : tamaño de paso
    t_end  : tiempo final

    Retorna
    -------
    t_vals : array de tiempos
    y_vals : array de aproximaciones
    """
    n_steps = int(round((t_end - t0) / h))
    t_vals = np.zeros(n_steps + 1)
    y_vals = np.zeros(n_steps + 1)

    t_vals[0] = t0
    y_vals[0] = y0

    for i in range(n_steps):
        t_vals[i + 1] = t_vals[i] + h
        y_vals[i + 1] = y_vals[i] + h * f(t_vals[i], y_vals[i])

    return t_vals, y_vals


def print_euler_table(t_vals, y_vals, exact_vals):
    print("=" * 60)
    print("  MÉTODO DE EULER  (h = 0.2)")
    print("=" * 60)
    print(f"  {'t':>6}  {'y_Euler':>12}  {'y_exacta':>12}  {'|error|':>12}")
    print("  " + "-" * 48)
    for t, ye, yex in zip(t_vals, y_vals, exact_vals):
        err = abs(ye - yex)
        print(f"  {t:>6.2f}  {ye:>12.8f}  {yex:>12.8f}  {err:>12.8f}")
    print()


# ─────────────────────────────────────────
# 4. VISUALIZACIÓN
# ─────────────────────────────────────────

def plot_results(t_euler, y_euler, t_fine, y_exact):
    # Estilo visual
    bg = "#0d1117"
    fg = "#e6edf3"
    accent1 = "#58a6ff"   # azul — solución exacta
    accent2 = "#f78166"   # coral — Euler
    grid_c = "#21262d"

    fig = plt.figure(figsize=(12, 7), facecolor=bg)
    gs = gridspec.GridSpec(1, 2, width_ratios=[2, 1], wspace=0.35)

    # ── Panel izquierdo: curvas ──────────────────────────────────
    ax1 = fig.add_subplot(gs[0])
    ax1.set_facecolor(bg)
    for spine in ax1.spines.values():
        spine.set_edgecolor(grid_c)

    ax1.plot(t_fine, y_exact, color=accent1, linewidth=2.5,
             label="Solución exacta  $y = e^{-2t}$", zorder=3)
    ax1.plot(t_euler, y_euler, color=accent2, linewidth=2,
             linestyle="--", marker="o", markersize=7,
             markerfacecolor=accent2, markeredgecolor=bg, markeredgewidth=1.5,
             label="Método de Euler  (h = 0.2)", zorder=4)

    # Segmentos de error verticales
    y_exact_euler = exact_solution(t_euler)
    for te, ye, yex in zip(t_euler, y_euler, y_exact_euler):
        ax1.plot([te, te], [ye, yex], color="#8b949e", linewidth=0.8,
                 linestyle=":", zorder=2)

    ax1.set_xlabel("t", color=fg, fontsize=13)
    ax1.set_ylabel("y(t)", color=fg, fontsize=13)
    ax1.set_title("Comparación: Euler vs. Solución Exacta",
                  color=fg, fontsize=14, pad=14)
    ax1.tick_params(colors=fg)
    ax1.grid(True, color=grid_c, linewidth=0.7)
    ax1.legend(facecolor="#161b22", edgecolor=grid_c,
               labelcolor=fg, fontsize=10, loc="upper right")

    # ── Panel derecho: error absoluto ────────────────────────────
    ax2 = fig.add_subplot(gs[1])
    ax2.set_facecolor(bg)
    for spine in ax2.spines.values():
        spine.set_edgecolor(grid_c)

    errors = np.abs(y_euler - y_exact_euler)
    bars = ax2.bar(t_euler, errors, width=0.12, color=accent2,
                   alpha=0.85, edgecolor=bg, linewidth=0.8)

    # Etiquetas sobre barras
    for bar, err in zip(bars, errors):
        ax2.text(bar.get_x() + bar.get_width() / 2,
                 bar.get_height() + 0.00005,
                 f"{err:.5f}", ha="center", va="bottom",
                 color=fg, fontsize=7.5)

    ax2.set_xlabel("t", color=fg, fontsize=13)
    ax2.set_ylabel("|Error absoluto|", color=fg, fontsize=12)
    ax2.set_title("Error por paso", color=fg, fontsize=14, pad=14)
    ax2.tick_params(colors=fg)
    ax2.grid(True, color=grid_c, linewidth=0.7, axis="y")
    ax2.set_xlim(-0.15, 1.15)

    # Fórmula en el gráfico
    fig.text(0.5, 0.02,
             r"$\frac{dy}{dt} = -2y,\quad y(0)=1 \quad\Rightarrow\quad y(t)=e^{-2t}$",
             ha="center", color="#8b949e", fontsize=12)

    plt.suptitle("Ecuación Diferencial Separable — Método de Euler",
                 color=fg, fontsize=15, y=1.01, fontweight="bold")

    plt.savefig("resultado.png", dpi=150, bbox_inches="tight",
                facecolor=bg)
    print("  Gráfica guardada como  resultado.png")
    plt.show()


# ─────────────────────────────────────────
# 5. MAIN
# ─────────────────────────────────────────

if __name__ == "__main__":
    # Parámetros
    t0, y0 = 0.0, 1.0
    t_end  = 1.0
    h      = 0.2

    # Solución analítica
    print_analytical_solution()

    # Método de Euler
    t_euler, y_euler = euler_method(f, t0, y0, h, t_end)
    y_exact_euler    = exact_solution(t_euler)
    print_euler_table(t_euler, y_euler, y_exact_euler)

    # Curva exacta densa para graficar
    t_fine  = np.linspace(t0, t_end, 500)
    y_exact = exact_solution(t_fine)

    # Estadísticas de error
    errors = np.abs(y_euler - y_exact_euler)
    print(f"  Error máximo : {errors.max():.8f}")
    print(f"  Error medio  : {errors.mean():.8f}")
    print()

    # Gráfica
    plot_results(t_euler, y_euler, t_fine, y_exact)
