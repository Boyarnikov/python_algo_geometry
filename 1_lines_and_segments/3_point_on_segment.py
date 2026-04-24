"""Принадлежит ли точка P отрезку AB."""


def cross(ax_, ay_, bx_, by_):
    return ax_ * by_ - ay_ * bx_


def on_segment(a, b, p):
    # Шаг 1: коллинеарность
    c = cross(b[0] - a[0], b[1] - a[1], p[0] - a[0], p[1] - a[1])
    if c != 0:
        return False
    # Шаг 2: попадание в bounding box отрезка
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


if __name__ == "__main__":
    a = (0, 0)
    b = (6, 3)

    tests = [
        (2, 1),   # на отрезке
        (4, 2),   # на отрезке
        (8, 4),   # на прямой, но за b
        (3, 2),   # рядом, но не на прямой
        (0, 0),   # конец A
        (6, 3),   # конец B
    ]
    for p in tests:
        print(f"P={p}:", "да" if on_segment(a, b, p) else "нет")
