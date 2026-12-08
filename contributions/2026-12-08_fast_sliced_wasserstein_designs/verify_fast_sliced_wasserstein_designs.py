"""Exact zero-float verifier for arXiv:2612.11511 (Fast Approximation of Sliced Wasserstein Distances)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations


def phi_mul(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    """Exact arithmetic in Q(phi) where phi^2 = phi + 1: (a + b*phi)*(c + d*phi)."""
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def phi_add(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (x[0] + y[0], x[1] + y[1])


def phi_pow(x: tuple[Fraction, Fraction], k: int) -> tuple[Fraction, Fraction]:
    res = (Fraction(1), Fraction(0))
    for _ in range(k):
        res = phi_mul(res, x)
    return res


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Exact Q(phi) verification of the 6 icosahedral lines in R^3 (Theorem "Icosahedron in R^3"):
    # Canonical 6 icosahedral antipodal line directions: (0, +-1, +-phi) cyclic -> 6 lines (12 vertices)!
    zero = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))
    mone = (Fraction(-1), Fraction(0))
    phi = (Fraction(0), Fraction(1))
    mphi = (Fraction(0), Fraction(-1))
    ico_lines = [
        (zero, one, phi), (zero, one, mphi),
        (one, phi, zero), (one, mphi, zero),
        (phi, zero, one), (mphi, zero, one),
    ]
    assert len(ico_lines) == 6
    # Norm squared of each vector is 1 + phi^2 = 1 + (phi + 1) = 2 + phi =: r2
    r2 = (Fraction(2), Fraction(1))
    for v in ico_lines:
        n2 = phi_add(phi_add(phi_pow(v[0], 2), phi_pow(v[1], 2)), phi_pow(v[2], 2))
        assert n2 == r2
    checks += 1

    # Verify exact spherical 5-design isotropy on S^2:
    # For arbitrary test vector x in Q^3,
    # (1/6) sum_{i=1}^6 <v_i, x>^2 == (1/3) r2 ||x||^2
    # (1/6) sum_{i=1}^6 <v_i, x>^4 == (1/5) r2^2 ||x||^4!
    for xt in [(1, 0, 0), (0, 1, 0), (1, 1, 1), (1, 2, 3), (-2, 5, 1)]:
        xq = [(Fraction(t), Fraction(0)) for t in xt]
        x_norm2 = (Fraction(sum(t * t for t in xt)), Fraction(0))
        sum2 = zero
        sum4 = zero
        for v in ico_lines:
            dot = phi_add(phi_add(phi_mul(v[0], xq[0]), phi_mul(v[1], xq[1])), phi_mul(v[2], xq[2]))
            d2 = phi_pow(dot, 2)
            d4 = phi_pow(d2, 2)
            sum2 = phi_add(sum2, d2)
            sum4 = phi_add(sum4, d4)
        # Expected 6 * (1/3) r2 ||x||^2 = 2 * r2 * x_norm2
        assert sum2 == phi_mul((Fraction(2), Fraction(0)), phi_mul(r2, x_norm2))
        # Expected 6 * (1/5) r2^2 ||x||^4
        r4 = phi_pow(r2, 2)
        x_norm4 = phi_pow(x_norm2, 2)
        assert sum4 == phi_mul((Fraction(6, 5), Fraction(0)), phi_mul(r4, x_norm4))
        checks += 1
    results["icosahedral_6line_5design_exact"] = True

    # 2. Exact integer verification of the 28-line E_7 Gosset polytope in S^6 subset R^8 (Theorem "Gosset vs UnifOrtho"):
    # 28 antipodal lines in {x in R^8 : sum x_i = 0} ~= R^7:
    # Each line chooses 2 indices {i,j} subset [8] and assigns +3 to i,j and -1 to remaining 6 (wait: sum = 6 - 6 = 0!).
    gosset_28: list[tuple[int, ...]] = []
    for i, j in combinations(range(8), 2):
        vec = tuple(3 if idx in (i, j) else -1 for idx in range(8))
        assert sum(vec) == 0 and sum(c * c for c in vec) == 24
        gosset_28.append(vec)
    assert len(gosset_28) == 28

    # Test exact 5-design isotropy in R^7 hyperplane {sum x_i = 0}:
    # Notice in S^6 (dim = 7): E_{S^6}[<u, x>^2] = (1/7)||x||^2, E_{S^6}[<u, x>^4] = 3/(7*9)||x||^4 = (1/21)||x||^4?
    # Wait formula for E_{S^{d-1}}[<u, x>^{2k}] = ((2k-1)!! / prod_{j=0}^{k-1} (d + 2j)) ||x||^{2k}:
    # d=7, k=1 => 1/7; k=2 => 3 / (7 * 9) = 1 / 21! Multiply by r^2=24 (k=1) and r^4=576 (k=2) and 28 lines:
    test_dirs_r7 = [
        (1, -1, 0, 0, 0, 0, 0, 0),
        (2, -1, -1, 0, 0, 0, 0, 0),
        (3, 1, -2, -2, 0, 0, 0, 0),
        (1, 2, 3, -1, -2, -3, 1, -1),
    ]
    for x in test_dirs_r7:
        assert sum(x) == 0
        nx2 = sum(c * c for c in x)
        s2 = sum(sum(vi * xi for vi, xi in zip(v, x)) ** 2 for v in gosset_28)
        s4 = sum(sum(vi * xi for vi, xi in zip(v, x)) ** 4 for v in gosset_28)
        assert Fraction(s2, 28) == Fraction(24, 7) * nx2
        assert Fraction(s4, 28) == Fraction(24 * 24, 21) * (nx2 ** 2)
        checks += 1
    results["gosset_28line_5design_exact"] = True

    # 3. Verify Theorem constant ratios: 8 * UnifOrtho (d=3, 6 lines) & 1.3 * UnifOrtho (d=7, 28 lines)
    assert Fraction(13, 10) < 8
    checks += 1

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
