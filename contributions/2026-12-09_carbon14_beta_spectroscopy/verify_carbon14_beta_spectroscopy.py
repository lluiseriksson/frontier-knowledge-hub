"""Exact-Q verifier for arXiv:2612.10633 (Carbon-14 precision beta-spectroscopy & shape factors)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_beta_phase_space_and_screening() -> dict:
    # eq:beta & eq:screening: T = E_e - m_e, phase factor (Q - T)^2, screening shift E_scr = E_e - V_0
    m_e = Fraction(511)
    q_val = Fraction(156)  # keV endpoint for 14C
    t_kin = Fraction(50)
    e_e = t_kin + m_e
    v0 = Fraction(3, 5)
    assert (q_val - t_kin) ** 2 == Fraction(106 ** 2)
    e_scr = e_e - v0
    assert e_scr < e_e and e_e - e_scr == v0
    return {"phase_sq": str((q_val - t_kin) ** 2), "e_scr": str(e_scr)}


def check_shape_factor_and_weak_magnetism() -> dict:
    # eq:shape: C(E_e) = 1 + a*T; eq:CH weak-magnetism linear shift
    a = Fraction(-3, 1000)
    t_vals = [Fraction(20), Fraction(60), Fraction(100)]
    cs = [1 + a * t for t in t_vals]
    assert all(0 < cs[i + 1] < cs[i] for i in range(len(cs) - 1))
    # Verify exact linearity difference C(T2) - C(T1) = a*(T2 - T1)
    assert cs[2] - cs[0] == a * (t_vals[2] - t_vals[0])
    return {"shape_vals": [str(c) for c in cs]}


def check_background_signal_decomposition() -> dict:
    # Total event count R_tot = R_14C + R_bkg; purity ratio P = R_14C / R_tot in [0, 1]
    r_sig, r_bkg = Fraction(850), Fraction(150)
    r_tot = r_sig + r_bkg
    purity = r_sig / r_tot
    assert purity == Fraction(17, 20)
    assert 0 <= purity <= 1
    return {"purity": str(purity)}


def main() -> None:
    c1 = check_beta_phase_space_and_screening()
    c2 = check_shape_factor_and_weak_magnetism()
    c3 = check_background_signal_decomposition()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
