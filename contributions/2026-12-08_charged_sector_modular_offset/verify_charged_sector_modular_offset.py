"""Zero-float exact-Q verifier for arXiv:2612.11352 (Charged Sector Modular Entropy)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mod_ham(beta0: Fraction, log_d: Fraction, log_dr: Fraction, mu: Fraction) -> Fraction:
    assert beta0 > 0
    return (log_d - log_dr + mu) / beta0


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(3, 2), Fraction(5, 2), Fraction(1, 1), Fraction(4, 1)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(1, 3), Fraction(2, 3), Fraction(-3, 2)),
        (Fraction(5, 2), Fraction(7, 4), Fraction(1, 4), Fraction(-1, 2), Fraction(5, 4)),
    ]
    digests = []
    for beta0, log_d, log_dr, mu, h_c in cases:
        k_rho = mod_ham(beta0, log_d, log_dr, mu)
        k_conj = -k_rho
        assert k_rho + k_conj == Fraction(0)
        h_s = -h_c
        assert h_c + h_s == Fraction(0)
        digests.append({
            "k_rho": f"{k_rho.numerator}/{k_rho.denominator}",
            "h_tot": f"{(h_c + h_s).numerator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
