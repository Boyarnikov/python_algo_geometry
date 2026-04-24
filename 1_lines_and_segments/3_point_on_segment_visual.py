"""Визуализация: проверка принадлежности точки отрезку."""
import matplotlib.pyplot as plt


def on_segment(a, b, p):
    c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    if c != 0:
        return False
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


if __name__ == "__main__":
    a = (0, 0)
    b = (6, 3)
    tests = [(2, 1), (4, 2), (8, 4), (3, 2), (0, 0), (6, 3)]

    fig, ax = plt.subplots(figsize=(8, 5))
    # Пунктир — продолжение прямой
    ax.plot([-2, 10], [-1, 5], "k--", lw=0.8, alpha=0.4)
    # Отрезок
    ax.plot([a[0], b[0]], [a[1], b[1]], "k-", lw=3)
    ax.plot(*a, "ks"); ax.text(a[0] - 0.4, a[1] - 0.3, "A", fontsize=13)
    ax.plot(*b, "ks"); ax.text(b[0] + 0.1, b[1] + 0.1, "B", fontsize=13)

    for p in tests:
        ok = on_segment(a, b, p)
        ax.plot(*p, "o", color="green" if ok else "red", markersize=10)
        ax.text(p[0] + 0.15, p[1] + 0.15, str(p), fontsize=10,
                color="green" if ok else "red")

    ax.set_title("Зелёное — на отрезке, красное — нет")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.set_xlim(-2, 10)
    ax.set_ylim(-1, 5)
    plt.show()
