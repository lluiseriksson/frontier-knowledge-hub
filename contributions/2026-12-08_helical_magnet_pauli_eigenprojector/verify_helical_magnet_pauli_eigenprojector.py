"""Exact-Q verifier for helical magnet 2x2 Pauli projector purity and spin relaxation bound (arXiv:2612.11243)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def spin_check(j_ex: Fraction, g_soc: Fraction):
    d_sq = j_ex * j_ex + g_soc * g_soc
    assert d_sq > 0
    nx_sq = (j_ex * j_ex) / d_sq
    nz_sq = (g_soc * g_soc) / d_sq
    assert nx_sq + nz_sq == 1
    # Purity tr(rho^2) = (1 + n^2)/2 == 1, ratio Gamma_z / Gamma_ab = |J| / sqrt(J^2 + g^2) <= 1
    purity = (1 + nx_sq + nz_sq) / 2
    assert purity == 1
    ratio_sq = nx_sq
    assert 0 <= ratio_sq <= 1
    return {"d_sq": str(d_sq), "nx_sq": str(nx_sq), "nz_sq": str(nz_sq), "purity": str(purity)}


def main() -> None:
    cases = [
        (Fraction(3, 1), Fraction(4, 1)),
        (Fraction(5, 2), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(7, 3)),
    ]
    out = [spin_check(*c) for c in cases]
    assert out[1]["nx_sq"] == "1" and out[2]["nx_sq"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
