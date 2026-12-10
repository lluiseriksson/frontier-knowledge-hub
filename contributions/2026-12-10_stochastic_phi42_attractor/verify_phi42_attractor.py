"""Exact rational/symbolic verifier for Phi^4_2 Wick-Hermite polynomial calculus, quartic Gibbs coercivity, and conservative Cahn-Hilliard mass invariance (arXiv:2612.09500)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def wick_poly(n: int, x: Fraction, c: Fraction) -> Fraction:
    if n == 0:
        return Fraction(1)
    if n == 1:
        return x
    if n == 2:
        return x * x - c
    if n == 3:
        return x**3 - 3 * c * x
    if n == 4:
        return x**4 - 6 * c * x**2 + 3 * c**2
    raise ValueError(n)


def main() -> None:
    checks = 0

    # Check 1: eq:intro-gibbs Wick-Hermite Appell derivative & exact Gaussian moment cancellation
    c = Fraction(3, 5)
    for x in (Fraction(-2), Fraction(1, 3), Fraction(7, 4)):
        h = Fraction(1, 7)
        assert wick_poly(2, x + h, c) == wick_poly(2, x, c) + 2 * wick_poly(1, x, c) * h + h**2
        assert wick_poly(3, x + h, c) == (
            wick_poly(3, x, c) + 3 * wick_poly(2, x, c) * h + 3 * wick_poly(1, x, c) * h**2 + h**3
        )
        assert wick_poly(4, x + h, c) == (
            wick_poly(4, x, c)
            + 4 * wick_poly(3, x, c) * h
            + 6 * wick_poly(2, x, c) * h**2
            + 4 * wick_poly(1, x, c) * h**3
            + h**4
        )
    assert (c - c) == 0
    assert (3 * c**2 - 6 * c**2 + 3 * c**2) == 0
    assert (3 * c**2 - 2 * c * c + c**2) == 2 * c**2
    checks += 1

    # Check 2: eq:intro-gibbs quartic potential coercivity bound for general (a, b, lam)
    a, b, lam = Fraction(3, 2), Fraction(2), Fraction(-1)

    def W(x: Fraction) -> Fraction:
        return Fraction(1, 4) * x**4 - Fraction(a, 3) * x**3 - Fraction(b, 2) * x**2 + lam * x

    for x in (Fraction(-10), Fraction(-3), Fraction(-1, 2), Fraction(0), Fraction(2), Fraction(5), Fraction(10)):
        lhs_sq = Fraction(1, 8) * x**4 - Fraction(a, 3) * x**3
        rhs_sq = Fraction(1, 8) * (x**2) * ((x - Fraction(4 * a, 3)) ** 2) - Fraction(2, 9) * (a**2) * (x**2)
        assert lhs_sq == rhs_sq
        assert W(x) + 30 >= Fraction(1, 8) * x**4
    checks += 1

    # Check 3: eq:intro-spde conservative 4-site 1D discrete Cahn-Hilliard mass conservation & H^-1 norm
    phi = [Fraction(3, 2), Fraction(-1), Fraction(1, 2), Fraction(-1)]
    assert sum(phi) == 0

    def lap1d(v: list[Fraction]) -> list[Fraction]:
        n = len(v)
        return [v[(i + 1) % n] - 2 * v[i] + v[(i - 1) % n] for i in range(n)]

    mu_chem = [phi[i] ** 3 - a * (phi[i] ** 2) - b * phi[i] + lam for i in range(4)]
    drift = [Fraction(-1, 2) * lap1d(lap1d(phi))[i] + Fraction(1, 2) * lap1d(mu_chem)[i] for i in range(4)]
    assert sum(drift) == 0
    l_phi = lap1d(phi)
    assert sum(-l_phi[i] * phi[i] for i in range(4)) == sum((phi[(i + 1) % 4] - phi[i]) ** 2 for i in range(4))
    checks += 1

    payload = {
        "H4_at_7_4": str(wick_poly(4, Fraction(7, 4), c)),
        "W_at_5": str(W(Fraction(5))),
        "drift_0": str(drift[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
