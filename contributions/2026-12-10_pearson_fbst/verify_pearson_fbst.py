"""Exact zero-float verifier for arXiv:2612.09070 (Bootstrapped Pearson FBST)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def pearson_r_sq_and_t_sq(xs: list[Fraction], ys: list[Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    n = len(xs)
    mx = sum(xs) / Fraction(n)
    my = sum(ys) / Fraction(n)
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    r_sq = (sxy * sxy) / (sxx * syy)
    # Lagrange Cauchy-Schwarz defect sxx*syy - sxy^2 == sum_{i < j} ((xi-xj)(yi-yj) ...)^2
    lagrange_defect = Fraction(0)
    for i in range(n):
        for j in range(i + 1, n):
            dx = xs[i] - xs[j]
            dy = ys[i] - ys[j]
            # Wait: lagrange sum ((xi-mx)(yj-my) - (xj-mx)(yi-my))^2!
            det_ij = (xs[i] - mx) * (ys[j] - my) - (xs[j] - mx) * (ys[i] - my)
            lagrange_defect += det_ij * det_ij
    assert sxx * syy - sxy * sxy == lagrange_defect and lagrange_defect >= 0
    assert Fraction(0) <= r_sq <= Fraction(1)
    t_sq = Fraction(n - 2) * r_sq / (Fraction(1) - r_sq) if r_sq < 1 else Fraction(0)
    return r_sq, t_sq, lagrange_defect


def main() -> None:
    checks_passed = 0

    # Check 1: Pearson r^2 <= 1 via exact Lagrange Cauchy-Schwarz identity & t_obs^2 = (n-2)*r^2/(1-r^2) (eq:auto002, eq:auto005)
    xs = [Fraction(1), Fraction(2), Fraction(4), Fraction(6), Fraction(7)]
    ys = [Fraction(3), Fraction(5), Fraction(4), Fraction(9), Fraction(11)]
    r_sq, t_sq, defect = pearson_r_sq_and_t_sq(xs, ys)
    assert Fraction(0) < r_sq < Fraction(1)
    assert t_sq > 0
    checks_passed += 1

    # Check 2: Exact affine scale-shift invariance of r^2 under x -> a*x + b, y -> c*y + d (a, c != 0)
    xs_aff = [Fraction(3) * x + Fraction(7) for x in xs]
    ys_aff = [Fraction(-2) * y + Fraction(11) for y in ys]
    r_sq_aff, t_sq_aff, _ = pearson_r_sq_and_t_sq(xs_aff, ys_aff)
    assert r_sq_aff == r_sq and t_sq_aff == t_sq
    checks_passed += 1

    # Check 3: Perfect collinearity upper saturation r^2 == 1 (zero Lagrange defect) and orthogonal zero correlation r^2 == 0
    xs_col = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    ys_col = [Fraction(5), Fraction(8), Fraction(11), Fraction(14)]
    r2_col, _, def_col = pearson_r_sq_and_t_sq(xs_col, ys_col)
    assert r2_col == Fraction(1) and def_col == Fraction(0)
    xs_orth = [Fraction(-1), Fraction(0), Fraction(1), Fraction(0)]
    ys_orth = [Fraction(0), Fraction(-1), Fraction(0), Fraction(1)]
    r2_orth, t2_orth, _ = pearson_r_sq_and_t_sq(xs_orth, ys_orth)
    assert r2_orth == Fraction(0) and t2_orth == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09070",
        "checks": checks_passed,
        "r_sq": str(r_sq),
        "t_sq": str(t_sq),
        "defect": str(defect),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
