"""Карта ориентации: для каждой точки плоскости — знак orient(A, B, P)."""
import numpy as np
import matplotlib.pyplot as plt


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


if __name__ == "__main__":
    a = (1, 1)
    b = (5, 3)

    xs = np.linspace(-1, 7, 300)
    ys = np.linspace(-1, 5, 300)
    X, Y = np.meshgrid(xs, ys)

    # Знак векторного произведения по всей плоскости
    Z = (b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.contourf(X, Y, np.sign(Z), levels=[-1.5, -0.5, 0.5, 1.5],
                colors=["#fddbc7", "#f7f7f7", "#d1e5f0"])
    ax.plot([a[0], b[0]], [a[1], b[1]], "k-", lw=2)
    ax.plot(*a, "ko"); ax.text(a[0] - 0.3, a[1] - 0.3, "A", fontsize=14)
    ax.plot(*b, "ko"); ax.text(b[0] + 0.1, b[1] + 0.1, "B", fontsize=14)

    samples = [(4, 4), (4, 0), (3, 2)]
    for p in samples:
        s = orient(a, b, p)
        label = {1: "CCW", -1: "CW", 0: "колл."}[s]
        ax.plot(*p, "ro")
        ax.text(p[0] + 0.15, p[1] + 0.15, label, fontsize=11, color="darkred")

    ax.set_title("Знак orient(A, B, P): синяя зона = CCW, красная = CW")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
