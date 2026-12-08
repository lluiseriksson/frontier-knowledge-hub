"""Zero-float exact rational verification for arXiv:2612.11624 (OT Range & Mean Preservation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # Uniform source p1=3 -> target p2=2 with OT plan P_ij >= 0
    # Row sums = a_i = 1/3; Col sums = b_j = 1/2
    P = [
        [Fraction(1, 3), Fraction(0)],
        [Fraction(1, 6), Fraction(1, 6)],
        [Fraction(0), Fraction(1, 3)],
    ]
    assert all(sum(row) == Fraction(1, 3) for row in P)
    assert all(sum(P[i][j] for i in range(3)) == Fraction(1, 2) for j in range(2))
    checks += 1

    # Barycentric projection matrix W_{ij} = P_{ij} / b_j = 2 * P_{ij} (col stochastic)
    W = [[P[i][j] / Fraction(1, 2) for j in range(2)] for i in range(3)]
    for j in range(2):
        assert sum(W[i][j] for i in range(3)) == 1
        assert all(W[i][j] >= 0 for i in range(3))
    checks += 1

    samples = [
        [Fraction(-1, 2), Fraction(3, 4), Fraction(2)],
        [Fraction(1, 5), Fraction(1, 5), Fraction(1, 5)],
        [Fraction(10), Fraction(-4), Fraction(6)],
    ]
    for row in samples:
        lo, hi = min(row), max(row)
        aligned = [sum(row[i] * W[i][j] for i in range(3)) for j in range(2)]
        for val in aligned:
            assert lo <= val <= hi
        mean_src = sum(row) / 3
        mean_tgt = sum(aligned) / 2
        assert mean_src == mean_tgt
        checks += 1
        certs.append({"mean": str(mean_src), "a0": str(aligned[0]), "a1": str(aligned[1])})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
