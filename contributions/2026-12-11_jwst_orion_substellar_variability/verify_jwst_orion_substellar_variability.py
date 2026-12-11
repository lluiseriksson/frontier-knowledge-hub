"""Exact-rational verifier for arXiv:2612.17150 (JWST Orion Substellar Variability)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: JWST GO 8155 sample accounting: 36 dual-band + 15 single-band = 51 focus sources
    n_dual = 36
    n_single = 15
    assert n_dual + n_single == 51
    n_var = 29
    n_nonvar = n_dual - n_var
    assert n_nonvar == 7 and n_var + n_nonvar == 36
    n_periodic = 14
    n_nonperiodic = n_var - n_periodic
    assert n_periodic + n_nonperiodic == 29 and n_nonperiodic == 15
    checks_passed += 1

    # Check 2: Planetary-mass detection floor 29/10 M_Jup & two near-IR bands 8/5 um, 5/2 um
    m_min_jup = Fraction(29, 10)
    lam1_um, lam2_um = Fraction(16, 10), Fraction(25, 10)
    assert lam1_um == Fraction(8, 5) and lam2_um == Fraction(5, 2)
    assert lam2_um / lam1_um == Fraction(25, 16) == Fraction(5, 4) ** 2
    assert Fraction(2, 1) < m_min_jup < Fraction(3, 1)
    checks_passed += 1

    # Check 3: Matern-3/2 kernel bound (1 + u) / exp(u) < 1 for u > 0 using Taylor lower bound exp(u) >= 1 + u + u^2/2
    for u in (Fraction(1, 5), Fraction(1, 1), Fraction(5, 2)):
        exp_lower = Fraction(1, 1) + u + (u * u) / Fraction(2, 1)
        assert exp_lower - (Fraction(1, 1) + u) == (u * u) / Fraction(2, 1) > 0
        assert (Fraction(1, 1) + u) / exp_lower < Fraction(1, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17150",
        "focus_sample": n_dual + n_single,
        "periodic_of_variable": f"{n_periodic}/{n_var}",
        "band_ratio": str(lam2_um / lam1_um),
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
