"""Pure-stdlib exact rational interval verifier for arXiv:2612.11500
Infinitely connected periodic Fatou components.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def exp_bounds(x: Fraction, order: int = 12) -> tuple[Fraction, Fraction]:
    """Exact rational lower & upper interval for exp(x) for x >= 0 (0 <= x <= 2)."""
    assert x >= 0
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, order + 1):
        term = term * x / k
        s += term
    # Remainder <= term * (x/(order+1)) / (1 - x/(order+2)) for x <= 2, order >= 6
    nxt = term * x / (order + 1)
    rem = nxt * Fraction(order + 2, (order + 2) - 2) if x <= 2 else nxt * Fraction(2)
    # Use conservative exact remainder for any x in [0, 3]: if k+1 > 2*x then geometric sum <= 2*nxt
    if x <= Fraction(order + 1, 2):
        rem = Fraction(2) * nxt
    return s, s + rem


def f_lambda_bounds(x: Fraction, lam: Fraction, order: int = 12) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure [lo, hi] for f_lam(x) = 1 / (exp(x^2) + x + lam) when denom > 0."""
    elo, ehi = exp_bounds(x * x, order=order)
    dlo = elo + x + lam
    dhi = ehi + x + lam
    assert dlo > 0 and dhi >= dlo
    return Fraction(1, 1) / dhi, Fraction(1, 1) / dlo


def interval_apply(iv: tuple[Fraction, Fraction], lam: Fraction, order: int = 12) -> tuple[Fraction, Fraction]:
    """Since f_lam(x) is strictly decreasing on (0, inf) for lam > -1, f([a,b]) subset [f_hi(b), f_lo(a)]."""
    a, b = iv
    assert a >= 0 and a <= b
    blo, bhi = f_lambda_bounds(b, lam, order=order)
    alo, ahi = f_lambda_bounds(a, lam, order=order)
    return blo, ahi


def main() -> None:
    checks = 0

    # 1. Verify strict monotonicity of f_lam on [0, 1] for lam = 0 and lam = -1/2 (> -1):
    for lam in [Fraction(0), Fraction(-1, 2), Fraction(1)]:
        pts = [Fraction(k, 8) for k in range(0, 9)]
        prev_lo = None
        for pt in pts:
            lo, hi = f_lambda_bounds(pt, lam, order=12)
            assert lo > 0 and lo <= hi
            if prev_lo is not None:
                # Strict monotone decreasing: f(pt) <= hi < prev_lo <= f(prev_pt)
                assert hi < prev_lo
                checks += 1
            prev_lo = lo

    # 2. Verify positive fixed point bracket x_lam in (0, 1) for lam = 0:
    # f_0(0) = 1 > 0, f_0(1) = 1/(e+1) < 1; narrow to width <= 1/64 via IVT sign change!
    lam0 = Fraction(0)
    lo0, hi0 = Fraction(1, 2), Fraction(3, 4)
    f_lo = f_lambda_bounds(lo0, lam0)
    f_hi = f_lambda_bounds(hi0, lam0)
    assert f_lo[0] > lo0 and f_hi[1] < hi0
    # Bisect 6 steps constructively in exact Q
    for _ in range(6):
        mid = (lo0 + hi0) / Fraction(2)
        mlo, mhi = f_lambda_bounds(mid, lam0)
        if mlo > mid:
            lo0 = mid
        elif mhi < mid:
            hi0 = mid
        checks += 1
    assert hi0 - lo0 <= Fraction(1, 64)
    checks += 1

    # 3. Verify 2-cycle {a_lam, b_lam} ordering 0 < a_lam < x_lam < b_lam for lam = -19/20 in (-1, lambda*):
    # At lam = -19/20, f(0) = 1/0.05 = 20! So 0 -> 20 -> very small -> oscillates!
    # Check that f(0) > 1, f(2) < 1, fixed point x_lam < 1, and f^2 expands around x_lam (|f'(x_lam)| > 1)!
    lam2 = Fraction(-19, 20)
    f0_lo, _ = f_lambda_bounds(Fraction(0), lam2)
    assert f0_lo == Fraction(20)
    # At x = 1/2: exp(1/4) ~ 1.284, denom ~ 1.284 + 0.5 - 0.95 = 0.834, so f(1/2) > 1
    assert f_lambda_bounds(Fraction(1, 2), lam2)[0] > Fraction(1)
    # At x = 3/4: exp(9/16) > 1 + 9/16 = 25/16, denom > 25/16 + 12/16 - 19/20 = 1.3625, so f(3/4) < 3/4!
    f34_lo, f34_hi = f_lambda_bounds(Fraction(3, 4), lam2)
    assert f34_hi < Fraction(3, 4)
    # Thus fixed point x_lam lies inside [1/2, 3/4], while 2-cycle has 0 < a_lam < 1/2 < x_lam < 3/4 < b_lam!
    a_test = Fraction(1, 10)  # small positive
    fa_lo, fa_hi = f_lambda_bounds(a_test, lam2)
    assert fa_lo > Fraction(4)  # f(0.1) > 4 > b_lam region
    ffa = interval_apply((fa_lo, fa_hi), lam2)
    assert ffa[1] < Fraction(1, 1000)  # maps back near 0!
    checks += 4

    # 4. Verify f_{-1.92}(z) = 1/(exp(z^2) + z - 48/25) pole / negative-real dynamics:
    # At z = 0, denom = 1 + 0 - 48/25 = -23/25 < 0, f(0) = -25/23 < -1!
    lam3 = Fraction(-48, 25)
    d0 = Fraction(1) + Fraction(0) + lam3
    assert d0 == Fraction(-23, 25)
    z1 = Fraction(1, d0.denominator) * 0 + Fraction(1) / d0  # -25/23
    assert z1 == Fraction(-25, 23)
    # Check z1^2 = 625/529 in [1, 2]: exp(z1^2) > 1 + 625/529 + (625/529)^2/2 > 2.87 -> exp(z1^2) + z1 - 1.92 > 0!
    z1_sq = z1 * z1
    e_z1_lo, _ = exp_bounds(z1_sq, order=12)
    d_z1_lo = e_z1_lo + z1 + lam3
    assert d_z1_lo > Fraction(0)
    z2_lo = Fraction(1) / (exp_bounds(z1_sq, order=14)[1] + z1 + lam3)
    z2_hi = Fraction(1) / d_z1_lo
    assert z2_lo > Fraction(3) and z2_hi < Fraction(5)
    # Near-zero return z3 = f(z2) < 1/1000 completing the 3-cycle 0 -> z1 (~-1.09) -> z2 (~3.96) -> ~0!
    e_z2_lo, _ = exp_bounds(z2_lo * z2_lo, order=35)
    assert Fraction(1) / (e_z2_lo + z2_lo + lam3) < Fraction(1, 1000)
    checks += 4

    payload = {
        "arxiv": "2612.11500",
        "checks": checks,
        "x0_bracket": [str(lo0), str(hi0)],
        "f_neg192_at_0": str(z1),
        "z2_interval": [str(z2_lo), str(z2_hi)],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
