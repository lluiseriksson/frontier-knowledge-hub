"""Exact-Q verifier for stationary Hamilton-Jacobi / eikonal Bellman fixed points on metric networks (arXiv:2612.04100)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 5-vertex metric network with Dirichlet boundary u(0)=0, u(4)=2
    # Edges (u, v, length): (0,1,3), (1,2,2), (2,3,2), (3,4,2), (1,3,5), (0,2,6)
    edges = [
        (0, 1, Fraction(3)),
        (1, 2, Fraction(2)),
        (2, 3, Fraction(2)),
        (3, 4, Fraction(2)),
        (1, 3, Fraction(5)),
        (0, 2, Fraction(6)),
    ]
    adj = {i: [] for i in range(5)}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    # Solve exact discrete viscosity / Bellman fixed point by value iteration
    u = [Fraction(0), Fraction(100), Fraction(100), Fraction(100), Fraction(2)]
    for _ in range(10):
        u_new = list(u)
        for v in [1, 2, 3]:
            u_new[v] = min(u[nb] + w for nb, w in adj[v])
        u = u_new

    expected = [Fraction(0), Fraction(3), Fraction(5), Fraction(4), Fraction(2)]
    # Verify exact fixed point at interior vertices and 1-Lipschitz subsolution on ALL edges
    fp_ok = (u == expected) and all(u[v] == min(u[nb] + w for nb, w in adj[v]) for v in [1, 2, 3])
    lip_ok = all(abs(u[a] - u[b]) <= w for a, b, w in edges)
    ok &= (fp_ok and lip_ok)
    lines.append(f"network_5v_eikonal: u={[str(x) for x in u]} fp={fp_ok} subsolution={lip_ok}")

    # 2. Monotonicity & additive-shift equivariance (L^infty non-expansiveness) of Bellman operator
    def bellman(vec):
        return [vec[0]] + [min(vec[nb] + w for nb, w in adj[v]) for v in [1, 2, 3]] + [vec[4]]

    vA = [Fraction(0), Fraction(1), Fraction(4), Fraction(3), Fraction(2)]
    vB = [Fraction(0), Fraction(2), Fraction(6), Fraction(5), Fraction(2)]
    tA, tB = bellman(vA), bellman(vB)
    mono_ok = all(tA[i] <= tB[i] for i in range(5))
    c = Fraction(7, 3)
    tA_shift = bellman([x + c for x in vA])
    shift_ok = all(tA_shift[i] == tA[i] + c for i in range(5))
    nonexp_ok = max(abs(tA[i] - tB[i]) for i in range(5)) <= max(abs(vA[i] - vB[i]) for i in range(5))
    ok &= (mono_ok and shift_ok and nonexp_ok)
    lines.append(f"bellman_operator: mono={mono_ok} shift={shift_ok} nonexp={nonexp_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
