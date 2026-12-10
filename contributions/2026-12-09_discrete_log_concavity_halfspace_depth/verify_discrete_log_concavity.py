#!/usr/bin/env python3
"""Exact verifier for Discrete Log-Concavity & Half-Space Depth (arXiv:2612.09896)."""
from fractions import Fraction
import hashlib
import json
import math


def check_binomial_log_concavity_ratio():
    # Binomial(n, k)/2^n discrete log-concavity: p(k)^2 >= p(k-1)*p(k+1)
    # Exact algebraic ratio: p(k)^2 / (p(k-1)*p(k+1)) = (k + 1)*(n - k + 1) / (k*(n - k)) > 1!
    n = 8
    ratios = []
    for k in range(1, n):
        pk = Fraction(math.comb(n, k), 1 << n)
        pm = Fraction(math.comb(n, k - 1), 1 << n)
        pp = Fraction(math.comb(n, k + 1), 1 << n)
        ratio = (pk * pk) / (pm * pp)
        expected = Fraction((k + 1) * (n - k + 1), k * (n - k))
        assert ratio == expected > 1
        assert (k + 1) * (n - k + 1) - k * (n - k) == n + 1
        ratios.append(str(ratio))
    return ratios


def check_convex_roof_extension():
    # Eq (eq:convex-extension-definition): tilde_g(x) = sup {a(x) : a affine, a(k) <= k^2 for k in Z}.
    # At half-integers k + 1/2, supporting chord through k and k+1 gives k^2 + (2k+1)*(1/2) = k^2 + k + 1/2?
    # Wait: slope is ((k+1)^2 - k^2) = 2k + 1, so chord a(x) = k^2 + (2k+1)(x - k) at x = k + 1/2 is k^2 + k + 1/2!
    # Check it lies <= m^2 for ALL integers m in [-5..5] (since m^2 - a(m) = (m - k)*(m - k - 1) >= 0)!
    mids = []
    for k in range(-2, 4):
        x = Fraction(2 * k + 1, 2)
        val = k * k + (2 * k + 1) * (x - k)
        for m in range(-5, 6):
            aff_m = k * k + (2 * k + 1) * (m - k)
            assert m * m - aff_m == (m - k) * (m - k - 1) >= 0
        mids.append(str(val))
    return mids


def check_halfspace_depth_and_jensen_gap():
    # Exact discrete 9-point cloud in Z^2 + Tukey half-space depth across 8 rational normals:
    pts = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    normals = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]
    c = (0, 0)
    depth_center = min(
        Fraction(sum(1 for p in pts if p[0] * th[0] + p[1] * th[1] >= 0), len(pts))
        for th in normals
    )
    assert depth_center == Fraction(2, 3)  # 6/9 on diagonal halfspaces!
    # Check Eq (eq:phi-convex-inequality) Jensen gap on quadratic potential:
    T = Fraction(4)
    x, y, u = Fraction(1, 2), Fraction(-1, 3), Fraction(1, 5)
    gaps = []
    for t in [Fraction(1), Fraction(2), Fraction(3)]:
        s_pt = y + T * u
        lhs = ((1 - t / T) * x + (t / T) * s_pt) ** 2
        rhs = (1 - t / T) * (x * x) + (t / T) * (s_pt * s_pt)
        gap = rhs - lhs
        assert gap == (t / T) * (1 - t / T) * ((x - s_pt) ** 2) > 0
        gaps.append(str(gap))
    return str(depth_center), gaps


def main():
    r1 = check_binomial_log_concavity_ratio()
    r2 = check_convex_roof_extension()
    r3 = check_halfspace_depth_and_jensen_gap()
    cert = {
        "paper": "2612.09896",
        "title": "Discrete log-concavity: Integrability, half-space depth, and random polytopes",
        "checks": 3,
        "ratios": r1[:4],
        "mids": r2,
        "depth_center": r3[0],
        "jensen_gaps": r3[1],
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 RAT={r1[:3]} DEPTH={r3[0]} GAP0={r3[1][0]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
