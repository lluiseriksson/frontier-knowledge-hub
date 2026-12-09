"""Exact-Q verifier for arXiv:2612.10985 (Josephson ring N_eff harmonic mean & Kirchhoff bounds)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ring_neff(n1: int, n2: int, i_c: Fraction, sin_t1: Fraction, sin_t2: Fraction) -> dict[str, str]:
    assert n1 >= 1 and n2 >= 1 and i_c > 0
    assert Fraction(-1, 1) <= sin_t1 <= Fraction(1, 1) and Fraction(-1, 1) <= sin_t2 <= Fraction(1, 1)
    # N_eff^{-2} = (1/2)*(1/n1^2 + 1/n2^2) => n_eff_sq = 2*n1^2*n2^2 / (n1^2 + n2^2)
    n1_sq, n2_sq = n1 * n1, n2 * n2
    n_eff_sq = Fraction(2 * n1_sq * n2_sq, n1_sq + n2_sq)
    assert min(n1_sq, n2_sq) <= n_eff_sq <= max(n1_sq, n2_sq)
    if n1 == n2:
        assert n_eff_sq == n1_sq
    i_tot = i_c * (sin_t1 + sin_t2)
    assert abs(i_tot) <= 2 * i_c
    return {"n_eff_sq": str(n_eff_sq), "i_tot": str(i_tot), "i_bound": str(2 * i_c)}


def main() -> None:
    cases = [
        (4, 4, Fraction(3, 2), Fraction(1, 1), Fraction(1, 1)),
        (3, 6, Fraction(2, 1), Fraction(3, 5), Fraction(-4, 5)),
        (2, 5, Fraction(1, 2), Fraction(0, 1), Fraction(1, 2)),
    ]
    out = [check_ring_neff(*c) for c in cases]
    assert out[0]["n_eff_sq"] == "16" and out[0]["i_tot"] == "3"
    assert out[1]["n_eff_sq"] == "72/5"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
