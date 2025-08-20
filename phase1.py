def solve_quadratic(a, b, c):
    d = b*b - 4*a*c
    if d > 0:
        r1 = (-b + d**0.5) / (2*a)
        r2 = (-b - d**0.5) / (2*a)
        return f"Two real roots: {r1:.4f}, {r2:.4f}"
    elif d == 0:
        r = -b / (2*a)
        return f"One real root: {r:.4f}"
    else:
        return "Complex roots not handled yet."

def main():
    print("Phase 1 - Basic Quadratic Solver (real roots only)")
    a, b, c = 1, -5, 6
    print(f"Equation: {a}x^2 + {b}x + {c} = 0")
    print(solve_quadratic(a, b, c))

if __name__ == "__main__":
    main()
