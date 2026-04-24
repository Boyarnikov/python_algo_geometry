"""Визуализация базовых операций: сумма векторов, dot, cross."""
import matplotlib.pyplot as plt


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def draw_vector(ax, start, vec, color, label):
    ax.annotate(
        "",
        xy=add(start, vec),
        xytext=start,
        arrowprops=dict(arrowstyle="->", color=color, lw=2),
    )
    mid = (start[0] + vec[0] / 2, start[1] + vec[1] / 2)
    ax.text(mid[0] + 0.1, mid[1] + 0.1, label, color=color, fontsize=12)


if __name__ == "__main__":
    origin = (0, 0)
    u = (4, 1)
    v = (1, 3)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Сумма векторов по правилу параллелограмма
    ax = axes[0]
    draw_vector(ax, origin, u, "tab:blue", "u")
    draw_vector(ax, origin, v, "tab:orange", "v")
    draw_vector(ax, u, v, "tab:orange", "")
    draw_vector(ax, v, u, "tab:blue", "")
    draw_vector(ax, origin, add(u, v), "tab:green", "u+v")
    ax.set_title("Сумма векторов")
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_xlim(-1, 7)
    ax.set_ylim(-1, 6)

    # Смысл cross: знаковая площадь параллелограмма
    ax = axes[1]
    poly = [origin, u, add(u, v), v]
    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.fill(xs, ys, alpha=0.3, color="tab:green")
    draw_vector(ax, origin, u, "tab:blue", "u")
    draw_vector(ax, origin, v, "tab:orange", "v")
    ax.set_title(f"Площадь параллелограмма = |cross(u,v)| = {abs(cross(u, v))}")
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_xlim(-1, 7)
    ax.set_ylim(-1, 6)

    plt.tight_layout()
    plt.show()
