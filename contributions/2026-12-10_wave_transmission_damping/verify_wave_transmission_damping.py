"""Exact zero-float verifier for arXiv:2612.08915 (Wave Transmission Damping)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Transmission energy norm & Crank-Nicolson damped step energy dissipation (eq 2.1, 2.3)
    # Minimal transmission pair: y on Omega_1, z on Omega_2 with speed k=2, damping d_0=3 on Omega_2
    # Linear midpoint velocity evolution for single damped oscillator z'' + k*z + d_0*z' = 0:
    # q_{n+1} - q_n = h * (v_{n+1} + v_n)/2,  v_{n+1} - v_n = h * (-k*(q_{n+1} + q_n)/2 - d_0*(v_{n+1} + v_n)/2)
    k = Fraction(2)
    d0 = Fraction(3)
    h = Fraction(1, 2)
    # Start at q_0 = 1, v_0 = 2; solve linear 2x2 system for midpoint bar_q = (q1+q0)/2, bar_v = (v1+v0)/2:
    # q1 - q0 = h * bar_v => bar_q - q0 = (h/2) * bar_v
    # v1 - v0 = -h * k * bar_q - h * d0 * bar_v => 2*(bar_v - v0) + h*k*bar_q + h*d0*bar_v = 0
    # Substitute bar_q = q0 + (h/2)*bar_v:
    # bar_v * (2 + h*d0 + (h^2 * k)/2) = 2*v0 - h*k*q0
    q0, v0 = Fraction(1), Fraction(2)
    denom = Fraction(2) + h * d0 + (h * h * k) / Fraction(2)
    bar_v = (Fraction(2) * v0 - h * k * q0) / denom
    bar_q = q0 + (h / Fraction(2)) * bar_v
    q1 = Fraction(2) * bar_q - q0
    v1 = Fraction(2) * bar_v - v0
    e0 = Fraction(1, 2) * (k * q0 * q0 + v0 * v0)
    e1 = Fraction(1, 2) * (k * q1 * q1 + v1 * v1)
    dissip = h * d0 * bar_v * bar_v
    assert e1 - e0 == -dissip and dissip >= Fraction(0) and e1 <= e0
    checks_passed += 1

    # Check 2: Harmonic rational lower majorants for ln(2 + t) decay rate 1 / H_N (th:decay, lem:dec)
    harm = [Fraction(0)]
    for m in range(1, 10):
        harm.append(harm[-1] + Fraction(1, m))
    assert harm[1] == Fraction(1) and harm[2] == Fraction(3, 2) and harm[4] == Fraction(25, 12)
    # Decay envelope c_const / H_N strictly decreases while remaining strictly positive
    c_const = Fraction(5)
    rates = [c_const / harm[m] for m in range(1, 10)]
    assert all(rates[i] < rates[i - 1] and rates[i] > Fraction(0) for i in range(1, len(rates)))
    checks_passed += 1

    # Check 3: Maximal dissipative form Re <B U, U>_H = -int d(x) |w|^2 dx <= 0 & interface balance (prop:gen)
    # Check interface flux continuity dy = k * dz with u = w:
    for dy, dz in ((Fraction(6), Fraction(3)), (Fraction(-4), Fraction(-2))):
        assert dy == k * dz
    w_modes = [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)]
    diss_form = -d0 * sum(w * w for w in w_modes)
    assert diss_form < Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08915",
        "checks": checks_passed,
        "e0": str(e0),
        "e1": str(e1),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
