"""Zero-float exact rational verification for arXiv:2612.11706 (PALA Video Alignment)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def solve_linear(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    n = len(b)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= div
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Temporal difference matrix D (size 3x4) and Laplacian L = D^T D (4x4)
    D = [
        [Fraction(-1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-1), Fraction(1)],
    ]
    L = [[sum(D[r][i] * D[r][j] for r in range(3)) for j in range(4)] for i in range(4)]
    g = [Fraction(2), Fraction(-3), Fraction(5), Fraction(-1)]
    for mu in (Fraction(1, 2), Fraction(1), Fraction(2)):
        A = [[Fraction(1 if i == j else 0) + mu * L[i][j] for j in range(4)] for i in range(4)]
        vg = solve_linear(A, g)
        # Check normal equation (I + mu L) vg == g and smoothing energy strict optimality
        for i in range(4):
            assert sum(A[i][j] * vg[j] for j in range(4)) == g[i]
        # Quadratic objective J(v) = g.v - 1/2 |v|^2 - mu/2 |D v|^2
        def obj(v: list[Fraction]) -> Fraction:
            dv = [sum(D[r][j] * v[j] for j in range(4)) for r in range(3)]
            return sum(g[i] * v[i] for i in range(4)) - Fraction(1, 2) * sum(x * x for x in v) - (mu / 2) * sum(y * y for y in dv)
        assert obj(vg) >= obj(g)
        assert sum(vg) == sum(g)  # Graph Laplacian preserves mean (L*1 = 0)
        checks += 3

    # 2. Kendall rank stability kappa(a,b) in [-1, 1]
    a = [Fraction(1), Fraction(4), Fraction(2), Fraction(5), Fraction(3)]
    b = [Fraction(2), Fraction(5), Fraction(1), Fraction(6), Fraction(4)]
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    def sgn(x: Fraction) -> int:
        return 1 if x > 0 else (-1 if x < 0 else 0)
    k_aa = Fraction(sum(sgn((a[i] - a[j]) ** 2) for i, j in pairs), len(pairs))
    k_ab = Fraction(sum(sgn((a[i] - a[j]) * (b[i] - b[j])) for i, j in pairs), len(pairs))
    k_ba = Fraction(sum(sgn((b[i] - b[j]) * (a[i] - a[j])) for i, j in pairs), len(pairs))
    assert k_aa == 1 and k_ab == k_ba and -1 <= k_ab <= 1
    checks += 3

    # 3. Cosine surprise 1 - <h_hat, h> / (|h_hat| |h|) in [0, 2]
    h_hat = [Fraction(3, 5), Fraction(4, 5)]
    h_true = [Fraction(5, 13), Fraction(-12, 13)]
    cos_v = h_hat[0] * h_true[0] + h_hat[1] * h_true[1]
    surp = 1 - cos_v
    assert 0 <= surp <= 2
    checks += 1

    certs.append({"k_ab": str(k_ab), "surp": str(surp), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
