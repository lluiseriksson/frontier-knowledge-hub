#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10290 (NeutrinoPionBjorkenKinematics)."""

from fractions import Fraction
import hashlib
import json


def w_squared_dis(mass_p: Fraction, q2: Fraction, x_b: Fraction) -> Fraction:
    """Invariant hadronic mass squared W^2 = M^2 + Q^2 * (1 / x_B - 1)."""
    assert mass_p > 0 and q2 > 0 and Fraction(0, 1) < x_b <= Fraction(1, 1)
    return mass_p * mass_p + q2 * (Fraction(1, 1) / x_b - Fraction(1, 1))


def light_cone_norm_sq(v0: Fraction, v3: Fraction, v_perp_sq: Fraction) -> Fraction:
    """Exact v^2 = 2 * v^+ * v^- - |v_perp|^2 = v0^2 - v3^2 - |v_perp|^2."""
    # Since 2 * ((v0+v3)/sqrt(2)) * ((v0-v3)/sqrt(2)) == v0^2 - v3^2 identically on Q
    two_vp_vm = (v0 + v3) * (v0 - v3)
    assert two_vp_vm == v0 * v0 - v3 * v3
    return two_vp_vm - v_perp_sq


def check_bjorken_w2_identity() -> dict:
    # Check 1: W^2 = (p + q)^2 == M^2 + Q^2 * (1/x_B - 1) >= M^2 for x_B in (0, 1]
    m_p = Fraction(938, 1000)
    p_dot_q = Fraction(5, 1)
    q2 = Fraction(4, 1)
    x_b = q2 / (2 * p_dot_q)
    assert x_b == Fraction(2, 5)
    # p^2 = M^2, q^2 = -Q^2 => (p + q)^2 = M^2 + 2*p.q - Q^2
    w2_vec = m_p * m_p + 2 * p_dot_q - q2
    w2_xb = w_squared_dis(m_p, q2, x_b)
    assert w2_vec == w2_xb
    assert w2_xb > m_p * m_p
    # Elastic limit x_B = 1 => W^2 = M^2
    assert w_squared_dis(m_p, q2, Fraction(1, 1)) == m_p * m_p
    return {"x_b": str(x_b), "w2": str(w2_xb)}


def check_inelasticity_and_s_relation() -> dict:
    # Check 2: Exact DIS identity Q^2 = 2 * (p . l) * x_B * y via x_B = Q^2/(2 p.q) & y = p.q/(p.l)
    p_dot_l = Fraction(15, 1)
    p_dot_q = Fraction(6, 1)
    q2 = Fraction(3, 1)
    x_b = q2 / (2 * p_dot_q)
    y = p_dot_q / p_dot_l
    assert x_b == Fraction(1, 4) and y == Fraction(2, 5)
    assert q2 == 2 * p_dot_l * x_b * y
    return {"x_b": str(x_b), "y": str(y), "q2_check": str(2 * p_dot_l * x_b * y)}


def check_light_cone_and_momentum_transfer() -> dict:
    # Check 3: Light-cone norm v^2 = 2*v^+*v^- - v_perp^2 and t-channel transfer conservation q = l - l' = p' + l_pi - p
    v0, v3, v_perp_sq = Fraction(5, 1), Fraction(3, 1), Fraction(4, 1)
    v_sq = light_cone_norm_sq(v0, v3, v_perp_sq)
    assert v_sq == Fraction(12, 1)
    # Four-momentum conservation along component 0 and z: l + p = l' + l_pi + p'
    l0, p0, lp0, lpi0, pp0 = Fraction(10, 1), Fraction(1, 1), Fraction(6, 1), Fraction(3, 1), Fraction(2, 1)
    q0 = l0 - lp0
    delta0 = pp0 - p0
    assert q0 == delta0 + lpi0 == Fraction(4, 1)
    return {"v_sq": str(v_sq), "q0": str(q0)}


def main() -> None:
    c1 = check_bjorken_w2_identity()
    c2 = check_inelasticity_and_s_relation()
    c3 = check_light_cone_and_momentum_transfer()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
