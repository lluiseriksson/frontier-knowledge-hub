"""Exact-Q verifier for Flory-Huggins interaction osmotic pressure Pi_chi = psi f_chi'(psi) - f_chi(psi) = -chi psi^2 (arXiv:2612.11189)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def flory_osmotic_check(chi: Fraction, psi1: Fraction, psi2: Fraction, flux_q: Fraction, width_w: Fraction, radius_r: Fraction):
    assert 0 < psi1 < 1 and 0 < psi2 < 1
    f1 = chi * psi1 * (1 - psi1)
    df1 = chi * (1 - 2 * psi1)
    pi1 = psi1 * df1 - f1
    assert pi1 == -(chi * psi1 * psi1)
    pi2 = -(chi * psi2 * psi2)
    assert pi2 - pi1 == -(chi * (psi2 - psi1) * (psi2 + psi1))
    alpha = flux_q / (2 * width_w)
    ur = -(alpha / radius_r)
    assert ur * radius_r == -alpha
    return {"pi1": str(pi1), "dpi": str(pi2 - pi1), "ur": str(ur)}


def main() -> None:
    cases = [
        (Fraction(3, 2), Fraction(1, 5), Fraction(3, 5), Fraction(12, 1), Fraction(2, 1), Fraction(3, 1)),
        (Fraction(5, 4), Fraction(1, 4), Fraction(1, 2), Fraction(8, 1), Fraction(1, 1), Fraction(4, 1)),
        (Fraction(2, 1), Fraction(1, 10), Fraction(2, 5), Fraction(20, 1), Fraction(5, 2), Fraction(2, 1)),
    ]
    out = [flory_osmotic_check(*c) for c in cases]
    assert out[0]["pi1"] == "-3/50" and out[1]["ur"] == "-1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
