"""Сумма Минковского двух выпуклых многоугольников за O(n + m)."""


def start_index(poly):
    # Индекс самой нижней, при равенстве — самой левой вершины
    return min(range(len(poly)), key=lambda i: (poly[i][1], poly[i][0]))


def reorder(poly):
    # Ставим "нижне-левую" вершину первой, сохраняя CCW
    k = start_index(poly)
    return poly[k:] + poly[:k]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def minkowski_sum(A, B):
    # Предусловие: A, B — выпуклые CCW
    A = reorder(A) + [reorder(A)[0], reorder(A)[1]]
    B = reorder(B) + [reorder(B)[0], reorder(B)[1]]

    n = len(A) - 2
    m = len(B) - 2
    i = j = 0
    result = []
    while i < n or j < m:
        result.append((A[i][0] + B[j][0], A[i][1] + B[j][1]))
        # Какое из двух следующих рёбер имеет меньший полярный угол?
        if i >= n:
            j += 1; continue
        if j >= m:
            i += 1; continue
        c = cross(
            (A[i + 1][0] - A[i][0], A[i + 1][1] - A[i][1]),
            (B[j + 1][0] - B[j][0], B[j + 1][1] - B[j][1]),
        )
        if c > 0:
            i += 1
        elif c < 0:
            j += 1
        else:
            i += 1; j += 1  # параллельные рёбра сливаются
    return result


if __name__ == "__main__":
    A = [(0, 0), (2, 0), (2, 2), (0, 2)]           # CCW
    B = [(0, 0), (1, 0), (0, 1)]                    # CCW
    print("A (+) B =", minkowski_sum(A, B))
