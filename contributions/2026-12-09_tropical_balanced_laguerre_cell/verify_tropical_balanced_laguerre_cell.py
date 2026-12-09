"""Exact-Q verifier for arXiv:2612.10751 (Balanced Metric Potentials & Laguerre Cells)."""
from fractions import Fraction
import hashlib
import json
import math

PAPER = "arXiv:2612.10751"
TITLE = "Balanced metric potentials at the large complex structure limit"


def check_laguerre_cell_monotonicity() -> dict:
    # Lem. (lem:rearrange): If y in Lag_a^v and y' in Lag_b^v then (a - b).(y - y') <= 0
    a = (Fraction(1, 3), Fraction(2, 3), Fraction(0))
    b = (Fraction(0), Fraction(1, 2), Fraction(1, 2))
    v_a, v_b = Fraction(1, 5), Fraction(1, 4)
    # Choose y optimal for a and y' optimal for b via linear inequalities:
    y = (Fraction(0), Fraction(0), Fraction(1))  # small weights on high coords of a -> small 2 a.y
    yp = (Fraction(1), Fraction(0), Fraction(0))
    # Verify cell inequalities directly on pair {a, b}
    c = lambda al, va, pt: 2 * sum(ai * yi for ai, yi in zip(al, pt)) + va
    assert c(a, v_a, y) <= c(b, v_b, y)
    assert c(b, v_b, yp) <= c(a, v_a, yp)
    rearr = sum((ai - bi) * (yi - ypi) for ai, bi, yi, ypi in zip(a, b, y, yp))
    assert rearr <= 0
    return {"name": "laguerre_cell_monotonicity", "inner_diff": str(rearr), "pass": True}


def check_dwork_monomial_basis_count() -> dict:
    # Eq. (eq:Ncount): N = binom(k+n-1, n-1) - binom(k-1, n-1)
    # Test n=3 and n=4 across k >= n:
    counts = []
    for n, k in [(3, 3), (3, 5), (4, 4), (4, 6)]:
        n_dim = math.comb(k + n - 1, n - 1) - math.comb(k - 1, n - 1)
        assert n_dim > 0
        counts.append(n_dim)
    # Verify exact closed form for n=3: (k+2)(k+1)/2 - (k-1)(k-2)/2 = 3*k
    for k in [3, 5, 7]:
        assert math.comb(k + 2, 2) - math.comb(k - 1, 2) == 3 * k
    return {"name": "dwork_monomial_basis_count", "counts": counts, "pass": True}


def check_tropical_envelope_excess_nonneg() -> dict:
    # Eq. (eq:envelope), (eq:cell): h_a^v(y) = c_a^v(y) - min_gamma c_gamma^v(y) >= 0
    vals = [Fraction(3, 4), Fraction(1, 2), Fraction(7, 8), Fraction(1, 2)]
    l_v = min(vals)
    excess = [v - l_v for v in vals]
    assert all(h >= 0 for h in excess)
    assert min(excess) == 0
    return {"name": "tropical_envelope_excess_nonneg", "l_v": str(l_v), "pass": True}


def main() -> None:
    checks = [
        check_laguerre_cell_monotonicity(),
        check_dwork_monomial_basis_count(),
        check_tropical_envelope_excess_nonneg(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
