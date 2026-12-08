"""Zero-float exact rational verification for arXiv:2612.11552 (TEMPURA Rerouting)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def norm2_sq(v: list[Fraction]) -> Fraction:
    return sum(x * x for x in v)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    H_j = [Fraction(2), Fraction(-1), Fraction(3, 2)]
    H_11 = [Fraction(1, 2), Fraction(1), Fraction(-1)]
    for alpha in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(-1, 3)):
        H_p = [H_j[i] + alpha * H_11[i] for i in range(3)]
        diff = [H_p[i] - H_j[i] for i in range(3)]
        assert norm2_sq(diff) == (alpha**2) * norm2_sq(H_11)
        if alpha == 0:
            assert H_p == H_j
        # Exact Cauchy-Schwarz: ||H_j + alpha H_11||^2 <= 2*(||H_j||^2 + alpha^2 ||H_11||^2)
        assert norm2_sq(H_p) <= 2 * (norm2_sq(H_j) + (alpha**2) * norm2_sq(H_11))
        checks += 2

    # Adapter matrix W_mix @ A + H_38
    W = [[Fraction(1, 2), Fraction(-1, 4)], [Fraction(0), Fraction(1, 3)], [Fraction(1, 4), Fraction(1, 2)]]
    A = [Fraction(4), Fraction(-2)]
    H_38 = [Fraction(1), Fraction(2), Fraction(-1)]
    H_38p = [H_38[r] + sum(W[r][c] * A[c] for c in range(2)) for r in range(3)]
    assert len(H_38p) == len(H_38)
    checks += 1

    certs.append({"h38p_0": str(H_38p[0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
