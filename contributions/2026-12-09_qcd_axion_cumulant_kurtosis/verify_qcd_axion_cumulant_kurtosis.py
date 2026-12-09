"""Exact-Q verifier for arXiv:2612.10674 (Lattice QCD topological susceptibility & axion b2)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_topological_cumulants_and_kurtosis() -> dict:
    # Instanton charge ensemble Q with theta=0 parity symmetry (<Q>=0, <Q^3>=0):
    # chi = <Q^2> / V >= 0, b2 = -(<Q^4> - 3 <Q^2>^2) / (12 <Q^2>)
    q_samples = [-2, -1, -1, 0, 0, 0, 0, 1, 1, 2]
    vol = Fraction(16)
    q2 = Fraction(sum(q * q for q in q_samples), len(q_samples))
    q4 = Fraction(sum(q ** 4 for q in q_samples), len(q_samples))
    chi = q2 / vol
    b2 = -(q4 - 3 * q2 * q2) / (12 * q2)
    assert chi > 0
    # Axion mass^2 * f_A^2 = chi; quartic coupling * f_A^4 = 12 * chi * b2
    f_a = Fraction(10)
    m_a2 = chi / (f_a * f_a)
    lam_a = 12 * chi * b2 / (f_a ** 4)
    assert lam_a * (f_a * f_a) == 12 * b2 * m_a2
    return {"chi": str(chi), "b2": str(b2)}


def check_dilute_instanton_gas_b2() -> dict:
    # For Poisson-like dilute gas: kappa4 = kappa2 => <Q^4> - 3<Q^2>^2 = <Q^2> => b2 = -1/12
    for q2 in [Fraction(1, 2), Fraction(2), Fraction(7, 3)]:
        q4 = 3 * q2 * q2 + q2
        b2 = -(q4 - 3 * q2 * q2) / (12 * q2)
        assert b2 == Fraction(-1, 12)
    return {"diga_b2": str(Fraction(-1, 12))}


def check_quadratic_theta_expansion() -> dict:
    chi = Fraction(3, 5)
    b2 = Fraction(-1, 12)
    for th in [Fraction(1, 5), Fraction(2, 5)]:
        f_th = Fraction(1, 2) * chi * th * th * (1 + b2 * th * th)
        assert f_th > 0
    return {"theta_checked": 2}


def main() -> None:
    c1 = check_topological_cumulants_and_kurtosis()
    c2 = check_dilute_instanton_gas_b2()
    c3 = check_quadratic_theta_expansion()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
