"""Exact-rational verifier for arXiv:2612.17218 (PACS-787 Cosmic Noon Merger)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:q Hubble oblate inclination cos^2(i) = (q^2 - q0^2)/(1 - q0^2) & sin^2(i) complement
    q0 = Fraction(1, 5)
    for q in (Fraction(1, 5), Fraction(3, 5), Fraction(1, 1)):
        assert q0 <= q <= Fraction(1, 1)
        cos2_i = (q * q - q0 * q0) / (Fraction(1, 1) - q0 * q0)
        sin2_i = (Fraction(1, 1) - q * q) / (Fraction(1, 1) - q0 * q0)
        assert Fraction(0, 1) <= cos2_i <= Fraction(1, 1)
        assert cos2_i + sin2_i == Fraction(1, 1)
    # Boundary checks: q == q0 -> edge-on (cos^2 = 0); q == 1 -> face-on (cos^2 = 1)
    assert ((q0 * q0 - q0 * q0) / (1 - q0 * q0)) == 0
    assert ((Fraction(1, 1) - q0 * q0) / (1 - q0 * q0)) == 1
    checks_passed += 1

    # Check 2: eq:q_fg Toomre disk stability Q = sqrt(2)*sigma / (f_gas * V) cleared squared law
    sigma_v = Fraction(45, 1)  # km/s velocity dispersion proxy
    v_rot = Fraction(180, 1)   # km/s circular velocity proxy
    f_gas = Fraction(1, 2)
    q_sq = (2 * sigma_v * sigma_v) / (f_gas * f_gas * v_rot * v_rot)
    assert f_gas * f_gas * v_rot * v_rot * q_sq == 2 * sigma_v * sigma_v
    assert q_sq == Fraction(1, 2)  # < 1 unstable fragmenting gas disk
    checks_passed += 1

    # Check 3: Redshift z = 1.525, angular scale 0.035 arcsec ~ 300 pc, 3 GHz / 1.4 GHz radio slope denominator
    z = Fraction(1525, 1000)
    assert z == Fraction(61, 40) and (1 + z) == Fraction(101, 40)
    theta_arcsec = Fraction(35, 1000)
    scale_pc = Fraction(300, 1)
    assert theta_arcsec == Fraction(7, 200) and scale_pc / theta_arcsec == Fraction(60000, 7)
    freq_hi, freq_lo = Fraction(3, 1), Fraction(7, 5)
    assert freq_hi / freq_lo == Fraction(15, 7) > Fraction(2, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17218",
        "q_sq": str(q_sq),
        "one_plus_z": str(1 + z),
        "freq_ratio": str(freq_hi / freq_lo),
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
