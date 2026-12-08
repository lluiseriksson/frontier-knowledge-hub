"""Exact-Q verifier for ERA5 studentized prediction variance inflation v = 1 + 1/n_eff + (n/n_eff)*(y0-ybar)^2/S_yy (arXiv:2612.11187)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def era5_var_check(s: Fraction, mu_hat: Fraction, sigma_sq: Fraction, n_eff: int, n_samp: int, y0: Fraction, y_bar: Fraction, syy: Fraction):
    assert sigma_sq > 0 and n_eff > 0 and n_samp > 0 and syy > 0
    v = 1 + Fraction(1, n_eff) + Fraction(n_samp, n_eff) * ((y0 - y_bar) ** 2) / syy
    v_num = n_eff * syy + syy + n_samp * ((y0 - y_bar) ** 2)
    assert v == v_num / (n_eff * syy)
    assert v >= 1 + Fraction(1, n_eff)
    z_sq = ((s - mu_hat) ** 2) / (sigma_sq * v)
    assert z_sq >= 0
    return {"v": str(v), "z_sq": str(z_sq), "slack": str(v - 1 - Fraction(1, n_eff))}


def main() -> None:
    cases = [
        (Fraction(5, 1), Fraction(3, 1), Fraction(4, 1), 10, 20, Fraction(7, 1), Fraction(5, 1), Fraction(8, 1)),
        (Fraction(2, 1), Fraction(2, 1), Fraction(9, 4), 5, 10, Fraction(4, 1), Fraction(4, 1), Fraction(3, 1)),
        (Fraction(-1, 1), Fraction(2, 1), Fraction(1, 2), 8, 16, Fraction(3, 2), Fraction(5, 2), Fraction(4, 1)),
    ]
    out = [era5_var_check(*c) for c in cases]
    assert out[1]["z_sq"] == "0" and out[1]["slack"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
