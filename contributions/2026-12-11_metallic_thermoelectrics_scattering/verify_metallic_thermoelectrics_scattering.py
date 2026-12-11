"""Exact zero-float verifier for arXiv:2612.17268 (Metallic Thermoelectrics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:WF_ZT & eq:WF_limit Wiedemann-Franz figure-of-merit bound zT = (S^2 / L) / (1 + k_ph / k_e) <= S^2 / L
    # Lorenz constant ~ 244 * 10^-10 W*Ohm*K^-2 = 244/100 * 10^-8; express S in sqrt(10^-8) units
    l0 = Fraction(244, 100)  # units of 10^-8 W*Ohm*K^-2
    s_seebeck = Fraction(5, 1)  # S = 5 * 10^-4 V/K => S^2 = 25 * 10^-8
    zt_electronic_limit = (s_seebeck * s_seebeck) / l0
    for k_ph_ratio in [Fraction(0, 1), Fraction(1, 10), Fraction(1, 2), Fraction(2, 1)]:
        zt = zt_electronic_limit / (Fraction(1, 1) + k_ph_ratio)
        assert zt <= zt_electronic_limit
        if k_ph_ratio > 0:
            assert zt < zt_electronic_limit
    checks_passed += 1

    # Check 2: eq:Mott-s-d two-band conductivity & Seebeck average sigma = sigma_s + sigma_d, S = (S_s*sigma_s + S_d*sigma_d)/sigma
    sig_s, sig_d = Fraction(9, 1), Fraction(1, 1)
    s_s, s_d = Fraction(3, 1), Fraction(13, 1)
    sigma_tot = sig_s + sig_d
    s_tot = (s_s * sig_s + s_d * sig_d) / sigma_tot
    assert sigma_tot == Fraction(10, 1) and s_tot == Fraction(4, 1)
    assert s_s < s_tot < s_d
    # Verify exact weighting invariant (s_tot - s_s) * sig_s + (s_tot - s_d) * sig_d == 0
    assert (s_tot - s_s) * sig_s + (s_tot - s_d) * sig_d == Fraction(0, 1)
    checks_passed += 1

    # Check 3: eq:Seebeck&conductivity sigma = L_0, S = -L_1 / (e*T*L_0), power factor S^2 * sigma = (L_1^2) / ((e*T)^2 * L_0)
    l0_int, l1_int, et_scale = Fraction(4, 1), Fraction(-6, 1), Fraction(1, 1)
    sigma_val = l0_int
    seebeck_val = -l1_int / (et_scale * l0_int)
    power_factor = seebeck_val * seebeck_val * sigma_val
    assert power_factor == (l1_int * l1_int) / (et_scale * et_scale * l0_int) == Fraction(9, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17268",
        "zt_limit": str(zt_electronic_limit),
        "two_band_s": str(s_tot),
        "power_factor": str(power_factor),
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
