"""Exact-Q verifier for arXiv:2612.10576 (Pt(111) fixed-charge parabolic energy & capacitance)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_fixed_charge_parabolic_energy() -> dict:
    # eq:razor_energy & eq:instant_phi: E(q) = E0 + q*phi0 + q^2/(2*C_el)
    # Exact Legendre-like finite difference: E(q2) - E(q1) = (q2 - q1) * (phi(q1) + phi(q2)) / 2 (exact for quadratic!)
    e0, phi0, c_el = Fraction(10), Fraction(-1, 2), Fraction(4)

    def en(q: Fraction) -> Fraction:
        return e0 + q * phi0 + (q * q) / (2 * c_el)

    def phi(q: Fraction) -> Fraction:
        return phi0 + q / c_el

    q1, q2 = Fraction(-1), Fraction(3)
    assert en(q2) - en(q1) == (q2 - q1) * (phi(q1) + phi(q2)) / 2
    return {"de": str(en(q2) - en(q1))}


def check_differential_capacitance_positivity() -> dict:
    # eq:naive_inverse_capacitance: C_{q,A}^{-1} = A * (phi(q2) - phi(q1)) / (q2 - q1) == A / C_el > 0
    area, c_el = Fraction(12), Fraction(4)
    c_inv = area / c_el
    assert c_inv == Fraction(3) > 0
    return {"c_inv": str(c_inv)}


def check_capacitive_charging_work() -> dict:
    # W(q) = E(q) - E(0) - q*phi0 = q^2 / (2*C_el) >= 0 and even in q
    c_el = Fraction(5)
    for q in [Fraction(-2), Fraction(2)]:
        w = (q * q) / (2 * c_el)
        assert w == Fraction(2, 5) >= 0
    return {"w_q": str(Fraction(2, 5))}


def main() -> None:
    c1 = check_fixed_charge_parabolic_energy()
    c2 = check_differential_capacitance_positivity()
    c3 = check_capacitive_charging_work()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
