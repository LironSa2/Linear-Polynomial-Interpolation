# Liron Sasonker, 207354366


def linear_interpolation(table, x_target):
    xs = [point[0] for point in table]
    ys = [point[1] for point in table]
    n = len(table)

    if x_target < xs[0] or x_target > xs[-1]:
        raise ValueError(f"x={x_target} מחוץ לתחום הטבלה [{xs[0]}, {xs[-1]}]")

    for i in range(n - 1):
        if xs[i] <= x_target <= xs[i + 1]:
            x0, x1 = xs[i], xs[i + 1]
            y0, y1 = ys[i], ys[i + 1]
            return y0 + (y1 - y0) * (x_target - x0) / (x1 - x0)


def polynomial_interpolation(table, x_target):
    xs = [point[0] for point in table]
    ys = [point[1] for point in table]
    n = len(table)

    dd = [[0.0] * n for _ in range(n)]

    for i in range(n):
        dd[i][0] = ys[i]

    for j in range(1, n):
        for i in range(n - j):
            dd[i][j] = (dd[i + 1][j - 1] - dd[i][j - 1]) / (xs[i + j] - xs[i])

    coeffs = [dd[0][j] for j in range(n)]

    result = coeffs[n - 1]
    for i in range(n - 2, -1, -1):
        result = result * (x_target - xs[i]) + coeffs[i]

    return result, dd


def print_divided_differences_table(dd, table):
    n = len(table)
    print("\n  טבלת הפרשים המחולקים:")
    print("  " + "-" * 70)

    header = f"  {'x':>6}  {'y':>10}"
    for j in range(1, n):
        header += f"  {'סדר ' + str(j):>10}"
    print(header)
    print("  " + "-" * 70)

    for i in range(n):
        row = f"  {table[i][0]:>6.3f}  "
        for j in range(n - i):
            row += f"{dd[i][j]:>10.6f}  "
        print(row)

    print("  " + "-" * 70)
    print("  המקדמים שחולצו (האלכסון העליון):")
    coeffs_str = "  " + ",  ".join(f"a{j}={dd[0][j]:.6f}" for j in range(n))
    print(coeffs_str)


def main():
    table = [
        (1.0, 1.0),
        (2.0, 8.0),
        (3.0, 27.0),
        (4.0, 64.0),
        (5.0, 125.0),
    ]

    x_target = 2.5

    print("=" * 60)
    print("     אינטרפולציה – לינארית ופולינומיאלית")
    print("=" * 60)

    print("\nנקודות הטבלה:")
    print(f"  {'x':>8}  {'y':>10}")
    print("  " + "-" * 20)
    for px, py in table:
        print(f"  {px:>8.4f}  {py:>10.4f}")

    print(f"\nנקודת החיפוש: x = {x_target}")

    print("\n" + "=" * 60)
    print("  שיטת אינטרפולציה לינארית:")
    try:
        result_linear = linear_interpolation(table, x_target)
        xs = [p[0] for p in table]
        for i in range(len(table) - 1):
            if xs[i] <= x_target <= xs[i + 1]:
                x0, y0 = table[i]
                x1, y1 = table[i + 1]
                break
        print(f"  הקטע הנבחר: [{x0}, {x1}]")
        print(f"  תוצאה לינארית: f({x_target}) = {result_linear:.6f}")
    except ValueError as e:
        print(f"  שגיאה: {e}")
        result_linear = None

    print("\n" + "=" * 60)
    print("  שיטת אינטרפולציה פולינומיאלית (הפרשים מחולקים):")
    result_poly, dd = polynomial_interpolation(table, x_target)
    print_divided_differences_table(dd, table)
    print(f"\n  תוצאה פולינומיאלית: f({x_target}) = {result_poly:.6f}")

    print("\n" + "=" * 60)
    print("  סיכום:")
    if result_linear is not None:
        print(f"  לינארית      : f({x_target}) = {result_linear:.6f}")
    print(f"  פולינומיאלית : f({x_target}) = {result_poly:.6f}")
    print("=" * 60)


if __name__ == "__main__":
    main()
