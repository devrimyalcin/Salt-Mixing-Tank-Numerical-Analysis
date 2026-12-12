import math

# Exact analytical solution
def exact_solution(t):
    V = 100 + 2*t
    return V/5 - 10000/(V**1.5)


# Forward Euler numerical solver
def forward_euler(N):
    h = 50.0 / N
    S = 10.0
    results = []

    for n in range(N + 1):
        t = n * h

        exact = exact_solution(t)
        abs_error = abs(exact - S)
        rel_error = abs_error / abs(exact) * 100

        results.append({
            "n": n,
            "t": t,
            "numerical": S,
            "exact": exact,
            "abs_error": abs_error,
            "rel_error": rel_error
        })

        # Forward Euler update
        if n < N:
            S = S + h * (1 - 3*S/(100 + 2*t))

    return h, results


# Part 1: Complete step table for N = 10
h, data = forward_euler(10)

print("FORWARD EULER: N=10, h=5 min")
print("-" * 90)
print(" n    t       Euler       Exact       Abs.Error   Rel.Error")

for r in data:
    print(
        f"{r['n']:2d}  {r['t']:5.1f}  "
        f"{r['numerical']:10.4f}  "
        f"{r['exact']:10.4f}  "
        f"{r['abs_error']:10.4f}  "
        f"{r['rel_error']:8.2f}%"
    )


# Part 2: Grid refinement analysis
grids = [10, 20, 40, 80, 160, 320]

print("\nGRID REFINEMENT ANALYSIS")
print("-" * 65)
print(" N       h          Maximum Error    Observed Order")

previous_error = None

for N in grids:
    h, data = forward_euler(N)

    E_max = max(r["abs_error"] for r in data)

    if previous_error is None:
        order = "-"
    else:
        order = f"{math.log2(previous_error/E_max):.4f}"

    print(f"{N:3d}   {h:8.5f}      {E_max:.6f}        {order}")

    previous_error = E_max
