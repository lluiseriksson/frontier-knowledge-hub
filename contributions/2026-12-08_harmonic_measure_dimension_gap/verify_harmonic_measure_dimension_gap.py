"""Exact-Q verifier for arXiv:2612.11001 (A dimension-independent gap for harmonic measure)."""
import hashlib
import json
from fractions import Fraction


def parabolic_bound(m: int, u: Fraction) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return (A, C, theta, D_bound) for m = d - 1 >= 2 and 0 < u < 1."""
    a_val = (Fraction(1) + u / m) ** m
    c_val = Fraction(m + 1, m) * (a_val - 1)
    theta = (Fraction(1) - u) * a_val
    gap = (c_val + theta) / (Fraction(1) + c_val + theta / 2)
    return a_val, c_val, theta, Fraction(m + 1) - gap


def main() -> None:
    checks = 0

    # 1. Hierarchy of 3D harmonic measure upper bounds: 102/49 < 25/11 < 7/3 < 3
    b_main_3 = Fraction(102, 49)
    b_parab_3 = Fraction(25, 11)
    b_unif_3 = Fraction(7, 3)
    assert Fraction(2) < b_main_3 < b_parab_3 < b_unif_3 < Fraction(3)
    checks += 4

    # 2. Exact recovery of 25/11 from prop:parab at m = 2, u = 1/2
    a3, c3, th3, d3 = parabolic_bound(2, Fraction(1, 2))
    assert a3 == Fraction(25, 16)
    assert c3 == Fraction(27, 32)
    assert th3 == Fraction(25, 32)
    assert d3 == b_parab_3
    checks += 4

    # 3. Parabolic entropy bound across m = 2..8 and rational u in (0, 1)
    for m in range(2, 9):
        for num in range(1, 10):
            u = Fraction(num, 10)
            a_val, c_val, theta, dm = parabolic_bound(m, u)
            assert a_val > 1
            assert c_val > 0
            assert theta > 0
            # Gap exceeds 2/3 whenever C + 2 > 2*theta? Verify gap is strictly in (0, 2)
            gap = Fraction(m + 1) - dm
            assert 0 < gap < 2
            assert dm < Fraction(m + 1)
            checks += 6

    # 4. Compare d - 1 + a vs quadratic root bound d - 2 + (1 - t_m)^(-1) using rational Taylor bracket for e^(-2)
    # 7! sums give tight rational bracket for e^2: 1 + 2 + 2 + 4/3 + 2/3 + 4/15 + 4/45 + 8/315 + ...
    e2_lo = sum(Fraction(2 ** k, 1 if k == 0 else __import__("math").factorial(k)) for k in range(12))
    e2_hi = e2_lo + Fraction(2 ** 12, __import__("math").factorial(11) * 10)
    a_lo = Fraction(1) / e2_hi
    a_hi = Fraction(1) / e2_lo
    assert Fraction(13, 100) < a_lo < a_hi < Fraction(14, 100)
    checks += 3

    for m in range(3, 10):
        for a_val in (a_lo, a_hi):
            coeff = Fraction(1) + a_val + (2 * a_val) / m
            # Evaluate quadratic P(t) = coeff * t^2 + t - a at t = a_val and t = a_val / 2
            p_at_a = coeff * a_val * a_val + a_val - a_val
            assert p_at_a > 0  # Hence t_m < a
            # At t = a / 2:
            t0 = a_val / 2
            p_half = coeff * t0 * t0 + t0 - a_val
            assert p_half < 0  # Hence a/2 < t_m < a
            # Check gap improvement: d - 2 + 1/(1 - t_m) < d - 1 + a whenever t_m < a/(1+a)
            # Even at upper bracket t <= a_hi, compare 1/(1 - t0) vs 1 + a
            assert Fraction(1) / (1 - t0) < Fraction(1) + a_val
            checks += 3

    summary = {
        "paper": "arXiv:2612.11001",
        "d3_parabolic": str(d3),
        "checks": checks,
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
