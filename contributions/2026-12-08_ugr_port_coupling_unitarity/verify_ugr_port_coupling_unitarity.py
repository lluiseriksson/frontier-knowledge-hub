"""Exact-Q verifier for coupled-mode UGR radiation rate conservation |d_u|^2 + |d_d|^2 = 2*gamma (arXiv:2612.11232)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ugr_check(rho: Fraction, tau: Fraction, c2: Fraction, s2: Fraction, gamma: Fraction):
    assert rho * rho + tau * tau == 1
    assert c2 + s2 == 1
    coeff = gamma / (1 + rho)
    du_sq = coeff * (tau * tau * c2 + (1 + rho) ** 2 * s2)
    dd_sq = coeff * ((1 + rho) ** 2 * c2 + tau * tau * s2)
    assert du_sq >= 0 and dd_sq >= 0
    assert du_sq + dd_sq == 2 * gamma
    return {"du_sq": str(du_sq), "dd_sq": str(dd_sq), "sum": str(du_sq + dd_sq)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(0, 1), Fraction(3, 5)),
        (Fraction(3, 5), Fraction(4, 5), Fraction(5, 13) ** 2, Fraction(12, 13) ** 2, Fraction(7, 4)),
        (Fraction(-5, 13), Fraction(12, 13), Fraction(4, 5), Fraction(1, 5), Fraction(2, 1)),
    ]
    out = [ugr_check(*c) for c in cases]
    assert out[0]["du_sq"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
