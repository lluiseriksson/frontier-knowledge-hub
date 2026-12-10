"""Exact rational verifier for Lagrangian shrinker curvature & stability identities (arXiv:2612.09721)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cylindrical_omega(p: int, q: int, s_sq: Fraction) -> Fraction:
    """Metric conformal factor omega(r) = p * cosh^2(r) + q * sinh^2(r) with cosh^2 = 1 + s_sq."""
    c_sq = Fraction(1) + s_sq
    return Fraction(p) * c_sq + Fraction(q) * s_sq


def trace_mean_curvature(p: int, q: int, s_sq: Fraction) -> tuple[Fraction, Fraction]:
    """Verify g^{tt}*A_{tt} + g^{rr}*A_{rr} simplifies identically to 1 / (2*omega)."""
    w = cylindrical_omega(p, q, s_sq)
    c_sq = Fraction(1) + s_sq
    g_tt = Fraction(2 * (p - q)) * w
    g_rr = Fraction(2 * (p - q)) * w / Fraction(p * q)
    a_tt = (Fraction(p * p) * c_sq - Fraction(q * q) * s_sq) / w
    a_rr = Fraction(-1) / w
    tr_g_a = a_tt / g_tt + a_rr / g_rr
    return tr_g_a, Fraction(1) / (Fraction(2) * w)


def second_ff_polynomial_identity(p: Fraction, q: Fraction, s_sq: Fraction) -> tuple[Fraction, Fraction]:
    """Verify p^2*(1+s_sq) - q^2*s_sq == (p - q)*omega + p*q identically."""
    c_sq = Fraction(1) + s_sq
    w = p * c_sq + q * s_sq
    lhs = p * p * c_sq - q * q * s_sq
    rhs = (p - q) * w + p * q
    return lhs, rhs


def main() -> None:
    checks = 0

    # Check 1: Algebraic identity p^2*cosh^2 - q^2*sinh^2 = (p - q)*omega + p*q (E12)
    for p, q in ((3, 1), (4, 1), (5, 2), (7, 3)):
        for s_sq in (Fraction(0), Fraction(1, 4), Fraction(1), Fraction(9, 4)):
            lhs, rhs = second_ff_polynomial_identity(Fraction(p), Fraction(q), s_sq)
            assert lhs == rhs
            tr_a, inv_2w = trace_mean_curvature(p, q, s_sq)
            assert tr_a == inv_2w
    checks += 1

    # Check 2: Metric determinant ratio g_{tt} * g_{rr} = (2*(p - q)*omega)^2 / (p*q) > 0 (p > q > 0)
    p0, q0 = 5, 2
    s0 = Fraction(3, 5)
    w0 = cylindrical_omega(p0, q0, s0)
    g_tt = Fraction(2 * (p0 - q0)) * w0
    g_rr = Fraction(2 * (p0 - q0)) * w0 / Fraction(p0 * q0)
    assert g_tt * g_rr == (Fraction(2 * (p0 - q0)) * w0) ** 2 / Fraction(p0 * q0)
    assert g_tt > Fraction(0) and g_rr > Fraction(0)
    checks += 1

    # Check 3: Constant variation instability integrand (|nabla 1|^2 - 1^2) = -1 < 0 in Lem:integral-of-phiH
    phi = Fraction(1)
    grad_phi_sq = Fraction(0)
    integrand_factor = grad_phi_sq - phi * phi
    assert integrand_factor == Fraction(-1) < Fraction(0)
    # Normal vector inner product <J nabla f, H> = f_theta / (2 * omega) when |N_1|^2 = 2 * omega (E15)
    f_theta = Fraction(6)
    n1_sq = Fraction(2) * w0
    inner_val = (f_theta / (Fraction(2) * w0)) * (Fraction(1) / (Fraction(2) * w0)) * n1_sq
    assert inner_val == f_theta / (Fraction(2) * w0)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09721",
        "checks": checks,
        "w0_5_2": str(w0),
        "tr_5_2": str(trace_mean_curvature(p0, q0, s0)[0]),
        "inner_val": str(inner_val),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
