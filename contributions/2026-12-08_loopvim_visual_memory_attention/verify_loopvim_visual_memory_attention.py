"""Zero-float exact rational verification for arXiv:2612.11715 (LoopViM Attention)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(c)] for i in range(r)]


def mat_vec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    alpha = [
        [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)],
    ]
    beta = [
        [Fraction(3, 4), Fraction(1, 4)],
        [Fraction(1, 3), Fraction(2, 3)],
        [Fraction(1, 2), Fraction(1, 2)],
    ]
    for row in alpha + beta:
        assert sum(row) == 1 and all(x >= 0 for x in row)
        checks += 1

    # Composed Markov broadcast-gather matrix M = beta @ alpha (3x3)
    M = mat_mul(beta, alpha)
    for row in M:
        assert sum(row) == 1 and all(x >= 0 for x in row)
        checks += 1

    # Convex-hull preservation on V_X and oscillation shrinkage
    V = [Fraction(-2), Fraction(1, 2), Fraction(5)]
    v_min, v_max = min(V), max(V)
    G = mat_vec(alpha, V)
    B = mat_vec(beta, G)
    assert all(v_min <= x <= v_max for x in G)
    assert all(v_min <= x <= v_max for x in B)
    assert max(B) - min(B) <= v_max - v_min
    checks += 3

    # Looped convergence on 2nd iteration
    V2 = mat_vec(M, V)
    assert B == V2
    V3 = mat_vec(M, V2)
    assert max(V3) - min(V3) <= max(V2) - min(V2)
    checks += 2

    certs.append({"osc_V1": str(v_max - v_min), "osc_V2": str(max(V2) - min(V2)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
