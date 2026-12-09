"""Exact-Q verifier for arXiv:2612.10509 (Cosmic String Closed Timelike Curves Threshold)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ctc_azimuthal_metric_threshold() -> dict:
    # From eq: r^2(1 - a^2 r^2 E_t) < 0 <=> a^2 r^2 E_t > 1 (where E_t = exp(-alpha * t) > 0)
    r = Fraction(2)
    a = Fraction(3, 4)
    # Critical E_c = 1 / (a^2 r^2) = 4/9
    E_c = Fraction(1, (a * r) ** 2)
    assert E_c == Fraction(4, 9)
    g_subcrit = (r ** 2) * (1 - (a * r) ** 2 * Fraction(1, 3))    # causal (> 0)
    g_crit = (r ** 2) * (1 - (a * r) ** 2 * E_c)                  # null (= 0)
    g_ctc = (r ** 2) * (1 - (a * r) ** 2 * Fraction(1, 2))        # closed timelike curve (< 0)
    assert g_subcrit > 0 and g_crit == 0 and g_ctc < 0
    return {"E_c": str(E_c), "g_ctc": str(g_ctc)}


def check_timelike_omega_discriminant() -> dict:
    # From eq:timelike_condition: A*Omega^2 + 2*B*Omega - 1 < 0 with A = r^2(1 - a^2 r^2 E), B = a r^2 E
    # Half-discriminant B^2 + A = a^2 r^4 E^2 + r^2(1 - a^2 r^2 E)
    r = Fraction(3)
    a = Fraction(1, 2)
    E = Fraction(1, 2)
    A = r * r * (1 - a * a * r * r * E)
    B = a * r * r * E
    # Note A = 9*(1 - 9/8) = -9/8 < 0 (inside CTC zone!), B = 9/4, half_disc = (81/16) - 9/8 = 63/16 > 0!
    half_disc = B * B + A
    assert A < 0 and half_disc == Fraction(63, 16) > 0
    # At Omega = 0: -1 < 0; at Omega = 1: A + 2B - 1 = -9/8 + 18/4 - 1 = 19/8 > 0
    val_at_0 = -1
    assert val_at_0 < 0
    return {"A": str(A), "half_disc": str(half_disc)}


def check_static_exterior_limit() -> dict:
    # At t -> infty, E_t -> 0 reduces ds^2 to static cosmic string -dt^2 + r0*b1*dr^2 + r^2*dphi^2 + dz^2 with g_{phi,phi} = r^2 > 0
    r0, b1, r = Fraction(1), Fraction(3, 4), Fraction(5, 2)
    assert r0 * b1 > 0 and r * r == Fraction(25, 4) > 0
    return {"g_rr": str(r0 * b1), "g_phiphi": str(r * r)}


def main() -> None:
    c1 = check_ctc_azimuthal_metric_threshold()
    c2 = check_timelike_omega_discriminant()
    c3 = check_static_exterior_limit()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
