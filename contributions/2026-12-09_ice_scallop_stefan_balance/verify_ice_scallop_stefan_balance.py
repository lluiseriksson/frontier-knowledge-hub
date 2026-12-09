#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10278 (IceScallopStefanBalance)."""

from fractions import Fraction
import hashlib
import json


def mean_slopes(d_h: Fraction, mu: Fraction, q_t: Fraction) -> tuple:
    """Eq: M_lee = 1 - d_h / (mu * q_t), M_rise = 1 + d_h / (mu * (1 - q_t))."""
    assert mu > 0 and Fraction(0, 1) < q_t < Fraction(1, 1)
    m_lee = Fraction(1, 1) - d_h / (mu * q_t)
    m_rise = Fraction(1, 1) + d_h / (mu * (Fraction(1, 1) - q_t))
    return m_lee, m_rise


def check_face_mean_mass_conservation() -> dict:
    # Check 1: eq:facebalance / eq:facemeans weighted mean conservation:
    # q_t * M_lee + (1 - q_t) * M_rise == 1 identically, and q_t*(1-M_lee) = (1-q_t)*(M_rise-1) = d_h/mu
    results = []
    for q_t in [Fraction(1, 4), Fraction(2, 5), Fraction(3, 5)]:
        d_h, mu = Fraction(1, 5), Fraction(4, 3)
        m_lee, m_rise = mean_slopes(d_h, mu, q_t)
        assert q_t * m_lee + (Fraction(1, 1) - q_t) * m_rise == Fraction(1, 1)
        assert q_t * (Fraction(1, 1) - m_lee) == (Fraction(1, 1) - q_t) * (m_rise - Fraction(1, 1)) == d_h / mu
        results.append({"q_t": str(q_t), "m_lee": str(m_lee), "m_rise": str(m_rise)})
    return {"samples": results}


def check_stefan_energy_balance() -> dict:
    # Check 2: eq:stefan rho_i * L_f * m_n = Q_w - Q_i => net melting m_n > 0 iff Q_w > Q_i
    rho_i, l_f = Fraction(917, 1000), Fraction(334, 1)
    q_w, q_i = Fraction(50, 1), Fraction(12, 1)
    m_n = (q_w - q_i) / (rho_i * l_f)
    assert m_n > Fraction(0, 1) and rho_i * l_f * m_n == q_w - q_i
    # Zero flux balance => stationary m_n = 0
    assert (q_w - q_w) / (rho_i * l_f) == Fraction(0, 1)
    return {"m_n": str(m_n)}


def check_kinematic_tangential_velocity() -> dict:
    # Check 3: eq:kin squared normal speed relation m_n^2 * (1 + s^2) == (V + c*s)^2 == c^2 * (mu + s)^2 when mu = V/c
    c_speed, mu, s = Fraction(3, 1), Fraction(4, 5), Fraction(3, 4)
    v_speed = mu * c_speed
    m_raw = v_speed + c_speed * s
    m_n_sq = (m_raw * m_raw) / (Fraction(1, 1) + s * s)
    assert m_raw == c_speed * (mu + s) == Fraction(93, 20)
    # 1 + (3/4)^2 = 25/16 => sqrt-free exact rational: m_n^2 = (93/20)^2 * 16/25 = (93/25)^2
    assert m_n_sq == Fraction(93, 25) ** 2
    return {"m_raw": str(m_raw), "m_n_sq": str(m_n_sq)}


def main() -> None:
    c1 = check_face_mean_mass_conservation()
    c2 = check_stefan_energy_balance()
    c3 = check_kinematic_tangential_velocity()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
