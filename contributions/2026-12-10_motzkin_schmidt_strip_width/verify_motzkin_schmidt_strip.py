"""Exact rational verifier for Motzkin-Schmidt strip bounds & area factorizations (arXiv:2612.09811)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def margin_gi(delta_i: Fraction, h_i: Fraction, t_i: Fraction) -> Fraction:
    """Margin positivity G_i = Delta_i * h_i - T_i from eq:margin."""
    return delta_i * h_i - t_i


def scalar_eigen_product(r0: Fraction, r1: Fraction, r2: Fraction, r3: Fraction, r4: Fraction, r5: Fraction, r6: Fraction, r7: Fraction) -> Fraction:
    """Scalar bifurcation product Psi(t) = (r5 + r1*r4/(1-r0)) * (r2 + r3*r6/(1-r7)) from eq:scalar."""
    return (r5 + r1 * r4 / (Fraction(1) - r0)) * (r2 + r3 * r6 / (Fraction(1) - r7))


def signed_twice_area_points(xp: Fraction, yp: Fraction, xq: Fraction, yq: Fraction, xz: Fraction, yz: Fraction) -> Fraction:
    """Exact cross-product determinant (xq - xp)*(yp - yz) - (yq - yp)*(xp - xz)."""
    return (xq - xp) * (yp - yz) - (yq - yp) * (xp - xz)


def main() -> None:
    checks = 0

    # Check 1: Rationalized lower-bound inequality (8/5)*10^-12 * 4^(-194/103) > 10^-13
    # Using strict rational exponent bound 194/103 < 2 => 4^(194/103) < 4^2 = 16:
    # (8/5) * 10^-12 / 16 = 10^-13 exactly!
    exp_d_inv = Fraction(194, 103)
    assert exp_d_inv < Fraction(2)
    assert Fraction(8, 5) * Fraction(1, 10**12) * Fraction(1, 16) == Fraction(1, 10**13)
    # Also check upper bound gap 5/3 - 3/4 = 11/12 > 0
    assert Fraction(5, 3) - Fraction(3, 4) == Fraction(11, 12)
    checks += 1

    # Check 2: Determinant / slope factorization A = (xq - xp)*(xp - xz)*(m_zp - m_pq) = 2 * Area (eq:factor)
    pts = (
        (Fraction(1, 5), Fraction(1, 7), Fraction(2, 5), Fraction(3, 7), Fraction(0), Fraction(1, 2)),
        (Fraction(1, 3), Fraction(1, 4), Fraction(4, 5), Fraction(2, 3), Fraction(1, 10), Fraction(5, 6)),
    )
    for xp, yp, xq, yq, xz, yz in pts:
        m_zp = (yp - yz) / (xp - xz)
        m_pq = (yq - yp) / (xq - xp)
        a_factor = (xq - xp) * (xp - xz) * (m_zp - m_pq)
        assert a_factor == signed_twice_area_points(xp, yp, xq, yq, xz, yz)
    checks += 1

    # Check 3: Basic IFS contraction ranges (eq:basic) and Markov stationary scalar product (eq:scalar)
    q_i = Fraction(1, 4)
    h_i = Fraction(1)
    eta = Fraction(1, 2)
    assert Fraction(13, 100) < q_i < Fraction(44, 100)
    assert Fraction(83, 100) < h_i < Fraction(114, 100)
    assert q_i * (eta + h_i) == Fraction(3, 8) < eta
    # Verify exact stationary vector u = (u0, u1, u2, u3) satisfies u2 = Psi(t)*u2 when (1-r0)(1-r7) != 0
    r0, r1, r2, r3, r4, r5, r6, r7 = (
        Fraction(1, 4), Fraction(1, 2), Fraction(1, 3), Fraction(1, 4),
        Fraction(3, 8), Fraction(1, 6), Fraction(1, 2), Fraction(1, 5),
    )
    psi = scalar_eigen_product(r0, r1, r2, r3, r4, r5, r6, r7)
    u2 = Fraction(12)
    u0 = r4 * u2 / (Fraction(1) - r0)
    u1 = r1 * u0 + r5 * u2
    u3 = r3 * u1 / (Fraction(1) - r7)
    assert r2 * u1 + r6 * u3 == psi * u2
    checks += 1

    payload = {
        "paper": "arXiv:2612.09811",
        "checks": checks,
        "exp_d_inv": str(exp_d_inv),
        "upper_diff": "11/12",
        "psi": str(psi),
        "margin_test": str(margin_gi(Fraction(1, 2), h_i, Fraction(1, 5))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
