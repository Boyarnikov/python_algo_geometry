"""Базовые операции над точками и векторами на плоскости."""


def sub(a, b):
    # Вектор из b в a
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def dot(u, v):
    # Скалярное произведение
    return u[0] * v[0] + u[1] * v[1]


def cross(u, v):
    # Векторное произведение (знаковая площадь параллелограмма)
    return u[0] * v[1] - u[1] * v[0]


def length(v):
    return (v[0] ** 2 + v[1] ** 2) ** 0.5


if __name__ == "__main__":
    a = (1, 2)
    b = (4, 6)

    ab = sub(b, a)
    print("Вектор AB:", ab)
    print("Длина AB:", length(ab))
    print("dot(AB, AB) = |AB|^2 =", dot(ab, ab))

    u = (1, 0)
    v = (0, 1)
    print("cross(e_x, e_y) =", cross(u, v))  # +1: левый поворот
    print("cross(e_y, e_x) =", cross(v, u))  # -1: правый поворот
