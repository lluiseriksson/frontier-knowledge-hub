"""Exact-Q verifier for EIF/DR propensity score identity (A - pi)/(pi(1-pi)) = A/pi - (1-A)/(1-pi) (arXiv:2612.11139)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def qte_eif_check(treat_a: int, pi_x: Fraction, m1: Fraction, m0: Fraction):
    assert treat_a in (0, 1) and 0 < pi_x < 1
    ipw = Fraction(treat_a, 1) / pi_x - Fraction(1 - treat_a, 1) / (1 - pi_x)
    resid = (Fraction(treat_a, 1) - pi_x) / (pi_x * (1 - pi_x))
    assert ipw == resid
    eif_score = ipw * (m1 if treat_a == 1 else m0)
    expected_eif = (m1 / pi_x) if treat_a == 1 else (-m0 / (1 - pi_x))
    assert eif_score == expected_eif
    return {"ipw": str(ipw), "eif_score": str(eif_score), "var_factor": str(pi_x * (1 - pi_x))}


def main() -> None:
    cases = [
        (1, Fraction(1, 4), Fraction(3, 2), Fraction(2, 1)),
        (0, Fraction(1, 4), Fraction(3, 2), Fraction(2, 1)),
        (1, Fraction(1, 2), Fraction(5, 1), Fraction(5, 1)),
    ]
    out = [qte_eif_check(*c) for c in cases]
    assert out[0]["ipw"] == "4" and out[1]["ipw"] == "-4/3" and out[2]["ipw"] == "2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
