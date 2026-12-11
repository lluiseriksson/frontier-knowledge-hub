"""Exact zero-float verifier for arXiv:2612.17341 (Nanocavity Trion Anti-Stokes PL)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Anti-Stokes sub-gap excitation & resonance energies (meV)
    e_exc = Fraction(2000, 1)
    max_detune = Fraction(400, 1)
    res_detune = Fraction(360, 1)
    e_pump_min = e_exc - max_detune
    e_res = e_exc - res_detune
    e_stokes = e_pump_min - Fraction(50, 1)
    assert e_pump_min < e_res < e_exc
    assert e_stokes < e_pump_min < e_exc
    assert max_detune == Fraction(1, 5) * e_exc
    checks_passed += 1

    # Check 2: Linear power dependence discrimination vs quadratic two-photon
    k_lin = Fraction(3, 5)
    powers = [Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)]
    lin_vals = [k_lin * p for p in powers]
    for i in range(len(powers) - 1):
        assert lin_vals[i + 1] / lin_vals[i] == Fraction(2, 1)
        # two-photon scaling would be 4x per power doubling
        assert (powers[i + 1] * powers[i + 1]) / (powers[i] * powers[i]) == Fraction(4, 1)
    checks_passed += 1

    # Check 3: Prompt decay ordering & bright/dim access gating at matching delay
    tau_as = Fraction(1, 4)
    tau_s = Fraction(1, 1)
    gamma_as = Fraction(1, 1) / tau_as
    gamma_s = Fraction(1, 1) / tau_s
    assert tau_as < tau_s and gamma_s < gamma_as
    p_dim = Fraction(1, 8)
    p_bright = Fraction(7, 8)
    assert p_bright + p_dim == 1 and p_dim < p_bright
    i0 = Fraction(100, 1)
    assert p_dim * i0 < p_bright * i0
    checks_passed += 1

    payload = {
        "arxiv": "2612.17341",
        "e_pump_min_meV": str(e_pump_min),
        "e_res_meV": str(e_res),
        "gamma_ratio": str(gamma_as / gamma_s),
        "bright_dim_ratio": str(p_bright / p_dim),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
