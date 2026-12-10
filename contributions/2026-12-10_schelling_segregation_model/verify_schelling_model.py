"""Exact zero-float verifier for arXiv:2612.09219 (Schelling Segregation Model)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:linsch & eq:hi linear threshold schedule h_i^R = h_max^R * (1 - (i - 1)/N_R)
    N_R = 8
    h_max = Fraction(4, 1)
    sched = [h_max * (1 - Fraction(i - 1, N_R)) for i in range(1, N_R + 1)]
    assert sched[0] == h_max and sched[-1] == h_max / N_R
    for k in range(N_R - 1):
        assert sched[k] > sched[k + 1] > Fraction(0)
        assert sched[k] - sched[k + 1] == h_max / N_R
    # eq:hi cumulative fraction i/N_R == sum_{j=1}^i 1/N_R
    assert sum(Fraction(1, N_R) for _ in range(N_R)) == Fraction(1)
    checks += 1

    # Check 2: eq:hRhB & eq:linschP uniform density P_K(h) = 1/h_max => int_{h(x)}^{h_max} P(h) dh == x
    # With h(x) = h_max * (1 - x) for x in [0, 1], cumulative integral (h_max - h(x)) / h_max == x!
    for x in [Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1)]:
        h_x = h_max * (1 - x)
        integral_val = (h_max - h_x) / h_max
        assert integral_val == x
        assert Fraction(0) <= h_x <= h_max
    checks += 1

    # Check 3: eq:fRX & eq:fBY coupled threshold recurrence map equilibrium check
    # Y = h_R(X) * X = a * (1 - X) * X, X = h_B(Y) * Y = a * (1 - Y) * Y (when h_max = a)
    a_coef = Fraction(2, 1)  # symmetric nontrivial fixed point at X* = Y* = 1 - 1/a = 1/2!
    x_star = Fraction(1) - Fraction(1) / a_coef
    y_star = a_coef * (1 - x_star) * x_star
    assert x_star == y_star == Fraction(1, 2)
    assert a_coef * (1 - y_star) * y_star == x_star
    checks += 1

    payload = {
        "sched_last": str(sched[-1]),
        "x_star": str(x_star),
        "step_diff": str(sched[0] - sched[1]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
