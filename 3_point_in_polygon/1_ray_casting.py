"""Принадлежность точки простому многоугольнику методом пускания луча."""


def point_in_polygon(poly, p):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        # Ребро пересекает горизонтальную линию y = p.y?
        if (y1 > p[1]) != (y2 > p[1]):
            x_cross = x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1)
            if p[0] < x_cross:
                inside = not inside
    return inside


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    tests = [(3, 1), (3, 3), (5, 3), (7, 2), (1, 1)]
    for p in tests:
        print(f"P={p}:", "внутри" if point_in_polygon(poly, p) else "снаружи")
