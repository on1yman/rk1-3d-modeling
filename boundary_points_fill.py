import math


def find_boundary_points(vertices):
    if len(vertices) < 3:
        raise ValueError("Многоугольник должен содержать не менее 3 вершин.")

    ys = [y for _, y in vertices]
    if min(ys) == max(ys):
        raise ValueError("Все вершины лежат на одной горизонтальной прямой.")

    boundary_points = {}
    n = len(vertices)

    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]

        if y1 == y2:
            continue

        if y1 > y2:
            x1, y1, x2, y2 = x2, y2, x1, y1

        y_start = math.ceil(y1)
        y_end = math.ceil(y2)
        dx_dy = (x2 - x1) / (y2 - y1)

        for y in range(y_start, y_end):
            x_intersect = x1 + (y - y1) * dx_dy
            boundary_points.setdefault(y, []).append(x_intersect)

    for y in boundary_points:
        boundary_points[y].sort()

    return dict(sorted(boundary_points.items()))


def fill_polygon_boundary_points(vertices):
    boundary_points = find_boundary_points(vertices)
    filled_pixels = set()

    for y, xs in boundary_points.items():
        for i in range(0, len(xs) - 1, 2):
            x_left = math.ceil(xs[i])
            x_right = math.floor(xs[i + 1])
            for x in range(x_left, x_right + 1):
                filled_pixels.add((x, y))

    return boundary_points, filled_pixels


def render_raster(vertices, filled_pixels, margin=1):
    xs = [x for x, _ in vertices]
    ys = [y for _, y in vertices]
    x_min, x_max = math.floor(min(xs)) - margin, math.ceil(max(xs)) + margin
    y_min, y_max = math.floor(min(ys)) - margin, math.ceil(max(ys)) + margin

    lines = []
    for y in range(y_max, y_min - 1, -1):
        row = ["#" if (x, y) in filled_pixels else "." for x in range(x_min, x_max + 1)]
        lines.append(f"y={y:>2} | " + " ".join(row))

    x_axis = "     +-" + "--" * (x_max - x_min + 1)
    x_labels = "       " + " ".join(f"{x % 10}" for x in range(x_min, x_max + 1))
    lines.append(x_axis)
    lines.append(x_labels)
    return "\n".join(lines)


def print_demo(title, vertices):
    print(title)
    print(f"Вершины: {vertices}")
    boundary_points, filled_pixels = fill_polygon_boundary_points(vertices)

    print("\nГраничные точки и интервалы заполнения по строкам:")
    print("-" * 66)
    for y, xs in boundary_points.items():
        points_str = ", ".join(f"{x:.2f}" for x in xs)
        spans = [
            f"[{math.ceil(xs[i])}, {math.floor(xs[i + 1])}]"
            for i in range(0, len(xs) - 1, 2)
        ]
        print(f"y = {y:>2} | граничные x: [{points_str:<24}] | интервалы: {', '.join(spans)}")

    print(f"\nВсего заполнено пикселей: {len(filled_pixels)}")
    print("\nРастровая сетка:")
    print(render_raster(vertices, filled_pixels))
    print("=" * 66)


if __name__ == "__main__":
    # Выпуклый многоугольник
    convex_polygon = [
        (2, 1),
        (10, 1),
        (12, 5),
        (6, 9),
        (1, 5),
    ]
    print_demo("Пример 1. Выпуклый многоугольник", convex_polygon)

    # Невыпуклый многоугольник
    concave_polygon = [
        (1, 1),
        (13, 1),
        (13, 9),
        (9, 9),
        (7, 4),
        (5, 9),
        (1, 9),
    ]
    print_demo("Пример 2. Невыпуклый многоугольник", concave_polygon)
