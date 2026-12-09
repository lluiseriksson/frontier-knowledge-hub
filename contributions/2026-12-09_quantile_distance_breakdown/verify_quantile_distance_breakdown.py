#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10318 (QuantileDistanceBreakdown)."""

from fractions import Fraction
import hashlib
import json


def ceil_div(num: int, den: int) -> int:
    """Exact ceil(num / den) for integer num >= 0, den > 0."""
    assert den > 0
    return (num + den - 1) // den


def breakdown_point_qdm(r: Fraction, n: int) -> Fraction:
    """Exact finite-sample replacement breakdown eps* = ceil(min(r, 1 - r) * n) / n."""
    assert n >= 1 and Fraction(0, 1) <= r <= Fraction(1, 1)
    m_rat = min(r, Fraction(1, 1) - r) * n
    k = ceil_div(m_rat.numerator, m_rat.denominator)
    return Fraction(k, n)


def check_breakdown_symmetry_and_envelope() -> dict:
    # Check 1: eps*(r, n) == eps*(1-r, n) and min(r, 1-r) <= eps* < min(r, 1-r) + 1/n
    rs = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)]
    max_eps = Fraction(0, 1)
    for n in [5, 6, 7, 10]:
        for r in rs:
            eps = breakdown_point_qdm(r, n)
            eps_sym = breakdown_point_qdm(Fraction(1, 1) - r, n)
            assert eps == eps_sym
            m = min(r, Fraction(1, 1) - r)
            assert m <= eps < m + Fraction(1, n)
            if eps > max_eps:
                max_eps = eps
    # Median breakdown n=5: ceil(5/2)/5 = 3/5; n=6: ceil(6/2)/6 = 1/2
    assert breakdown_point_qdm(Fraction(1, 2), 5) == Fraction(3, 5)
    assert breakdown_point_qdm(Fraction(1, 2), 6) == Fraction(1, 2)
    return {"median_n5": str(Fraction(3, 5)), "median_n6": str(Fraction(1, 2)), "max_eps": str(max_eps)}


def check_quantile_stability_triangle() -> dict:
    # Check 2: Metric triangle inequality keeps QDM_r within 2*R + D when corruptions k < ceil(min(r,1-r)*n)
    # 5 clean 1D metric points in [0, 2]; replace 2 points (< 3) with +1000
    pts_corrupted = [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1000, 1), Fraction(1000, 1)]
    # r = 1/2 -> k_rank = ceil(0.5 * 5) = 3rd smallest distance (0-indexed: idx 2)
    def qdm_obj(x: Fraction) -> Fraction:
        dists = sorted(abs(p - x) for p in pts_corrupted)
        return dists[2]
    assert qdm_obj(Fraction(1, 1)) == Fraction(1, 1)
    # At x = 10: at least 3 clean points in [0, 2] give distance >= 8 > 1
    assert qdm_obj(Fraction(10, 1)) == Fraction(10, 1) > qdm_obj(Fraction(1, 1))
    return {"qdm_at_1": str(qdm_obj(Fraction(1, 1))), "qdm_at_10": str(qdm_obj(Fraction(10, 1)))}


def check_geometric_median_sod() -> dict:
    # Check 3: Sum of Distances (SOD) optimality of geometric median in 1D metric space
    pts = [Fraction(1, 1), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1), Fraction(9, 1)]
    sod = lambda x: sum(abs(p - x) for p in pts)
    assert sod(Fraction(4, 1)) == 3 + 2 + 0 + 4 + 5 == 14
    assert sod(Fraction(5, 1)) == 4 + 3 + 1 + 3 + 4 == 15 > 14
    assert sod(Fraction(2, 1)) == 1 + 0 + 2 + 6 + 7 == 16 > 14
    return {"sod_median": str(sod(Fraction(4, 1)))}


def main() -> None:
    c1 = check_breakdown_symmetry_and_envelope()
    c2 = check_quantile_stability_triangle()
    c3 = check_geometric_median_sod()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
