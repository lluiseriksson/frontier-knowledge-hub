"""Exact zero-float verifier for arXiv:2612.09328 (Genus-Polynomial Zeros)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def F_eval(n_max: int, x: Fraction) -> list[Fraction]:
    vals = [Fraction(0), Fraction(1), Fraction(1) + x / 2]
    for n in range(3, n_max + 1):
        vals.append(vals[n - 1] + Fraction(n * (n - 1), 4) * x * vals[n - 2])
    return vals


def Q_eval(n_max: int, x: Fraction) -> list[Fraction]:
    vals = [Fraction(0), x, x ** 2 - Fraction(1, 2)]
    for n in range(3, n_max + 1):
        vals.append(x * vals[n - 1] - Fraction(n * (n - 1), 4) * vals[n - 2])
    return vals


def rising_factorial(t: Fraction, n: int) -> Fraction:
    res = Fraction(1)
    for k in range(n):
        res *= (t + k)
    return res


def main() -> None:
    checks = 0

    # Check 1: prop2:1 & prop2:2 exact recurrence and inversion duality Q_n(x) == x^n * F_n(-1 / x^2)
    for x in [Fraction(1), Fraction(2), Fraction(-3, 2), Fraction(5, 4)]:
        Q = Q_eval(8, x)
        F = F_eval(8, -Fraction(1) / (x ** 2))
        for n in range(1, 9):
            assert Q[n] == (x ** n) * F[n]
    checks += 1

    # Check 2: eq3 rising factorial signless Stirling numbers s(n, k) expansion t(t+1)...(t+n-1)
    # Build coefficients of prod_{k=0}^{n-1} (t + k)
    coeffs = [Fraction(1)]
    for k in range(6):
        new_coeffs = [Fraction(0)] * (len(coeffs) + 1)
        for j, c in enumerate(coeffs):
            new_coeffs[j] += k * c
            new_coeffs[j + 1] += c
        coeffs = new_coeffs
    assert coeffs == [Fraction(0), Fraction(120), Fraction(274), Fraction(225), Fraction(85), Fraction(15), Fraction(1)]
    for t in [Fraction(0), Fraction(1, 2), Fraction(2), Fraction(-3)]:
        poly_val = sum(c * (t ** k) for k, c in enumerate(coeffs))
        assert poly_val == rising_factorial(t, 6)
    checks += 1

    # Check 3: eq5 even/odd split t^n E_n(t^-2) + t^{n-1} O_n(t^-2)
    t_test = Fraction(3, 2)
    E6 = coeffs[6] + coeffs[4] * (t_test ** (-2)) + coeffs[2] * (t_test ** (-4)) + coeffs[0] * (t_test ** (-6))
    O6 = coeffs[5] + coeffs[3] * (t_test ** (-2)) + coeffs[1] * (t_test ** (-4))
    assert (t_test ** 6) * E6 + (t_test ** 5) * O6 == rising_factorial(t_test, 6)
    checks += 1

    payload = {
        "q8_at_2": str(Q_eval(8, Fraction(2))[8]),
        "f8_at_1": str(F_eval(8, Fraction(1))[8]),
        "stirling_sum_6": str(sum(coeffs)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
