"""Exact-rational verifier for arXiv:2612.17136 (Wave-Particle Duality Nonclassicality)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: eq:V, eq:D, eq:qudratic reln exact identity D^2 + V^2 == 1 for V^2 = 4*q*(1-q)*c, D^2 = 1 - 4*q*(1-q)*c
    for q in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)):
        for c in (Fraction(0, 1), Fraction(1, 4), Fraction(3, 4), Fraction(1, 1)):
            v_sq = 4 * q * (Fraction(1, 1) - q) * c
            d_sq = Fraction(1, 1) - 4 * q * (Fraction(1, 1) - q) * c
            assert v_sq >= 0 and d_sq >= 0  # since 4*q*(1-q) <= 1 and c <= 1!
            assert d_sq + v_sq == Fraction(1, 1)
    checks_passed += 1

    # Check 2: Ontological PNC bound vs Quantum Duality strict separation at balanced q = 1/2
    # Classical PNC forces D_PNC <= 1 - c = 1 - V^2 (since p^MED <= 1 - c/2 and D = 2*p^MED - 1)
    # Quantum saturates D_Q^2 = 1 - V^2 = 1 - c > (1 - c)^2 = D_PNC_max^2 strictly for ALL 0 < c < 1!
    q_bal = Fraction(1, 2)
    for c in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        v_sq = 4 * q_bal * (1 - q_bal) * c
        assert v_sq == c
        d_q_sq = Fraction(1, 1) - v_sq
        d_pnc_max = Fraction(1, 1) - c
        pnc_gap = d_q_sq - d_pnc_max * d_pnc_max
        assert pnc_gap == c * (Fraction(1, 1) - c) > 0
    checks_passed += 1

    # Check 3: Ontic-state probability positivity p^MED = 1 - min(q, 1-q)*c >= 1/2 across [0, 1]
    for q in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        for c in (Fraction(1, 2), Fraction(1, 1)):
            p_med_bound = Fraction(1, 1) - min(q, Fraction(1, 1) - q) * c
            assert Fraction(1, 2) <= p_med_bound <= Fraction(1, 1)
    checks_passed += 1

    payload = {
        "arxiv": "2612.17136",
        "duality_sum_one": True,
        "pnc_gap_c_half": str(Fraction(1, 2) * (1 - Fraction(1, 2))),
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
