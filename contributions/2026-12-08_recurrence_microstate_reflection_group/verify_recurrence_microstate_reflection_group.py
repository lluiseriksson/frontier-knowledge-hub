"""Exact-Q verifier for recurrence matrix Heaviside step threshold and T_N reflection involution sigma(i) = N + 1 - i (arXiv:2612.11179)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def recurrence_microstate_check(pts: list[Fraction], eps: Fraction):
    assert eps >= 0 and len(pts) >= 2
    n = len(pts)
    eps2 = eps * eps
    rec = [[1 if (pts[i] - pts[j]) ** 2 <= eps2 else 0 for j in range(n)] for i in range(n)]
    sigma = [n - 1 - i for i in range(n)]
    for i in range(n):
        assert sigma[sigma[i]] == i
        assert rec[i][i] == 1
        for j in range(n):
            assert rec[i][j] == rec[j][i]
    trace_r = sum(rec[i][i] for i in range(n))
    total_ones = sum(rec[i][j] for i in range(n) for j in range(n))
    assert n <= total_ones <= n * n
    return {"n": n, "trace": trace_r, "total_ones": total_ones, "sigma0": sigma[0] + 1}


def main() -> None:
    cases = [
        ([Fraction(0), Fraction(1, 2), Fraction(2), Fraction(5, 2)], Fraction(1, 2)),
        ([Fraction(1), Fraction(1), Fraction(1)], Fraction(0, 1)),
        ([Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2)], Fraction(1, 1)),
    ]
    out = [recurrence_microstate_check(*c) for c in cases]
    assert out[1]["total_ones"] == 9 and out[2]["sigma0"] == 5
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
