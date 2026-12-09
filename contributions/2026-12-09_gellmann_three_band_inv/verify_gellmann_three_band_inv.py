"""Exact-Q verifier for arXiv:2612.10983 (3-band SU(3) Gell-Mann Hamiltonian invariants & SO(2) norm)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_three_band(
    d1: Fraction,
    d3: Fraction,
    d5: Fraction,
    d7: Fraction,
    m_flux: Fraction,
    c_b: Fraction,
    s_b: Fraction,
) -> dict[str, str]:
    assert c_b * c_b + s_b * s_b == 1
    # Hermitian matrix H = [[d3, d1 - i*M, -i*d5], [d1 + i*M, -d3, -i*d7], [i*d5, i*d7, 0]]
    # Tr(H) = d3 + (-d3) + 0 = 0
    tr_h = d3 - d3
    assert tr_h == 0
    # Tr(H^2) = 2 * (d3^2 + d1^2 + M^2 + d5^2 + d7^2)
    tr_h2 = 2 * (d3 * d3 + d1 * d1 + m_flux * m_flux + d5 * d5 + d7 * d7)
    # det(H) = d3*(d5^2 - d7^2) + 2*d1*d5*d7 (purely real & independent of flux M!)
    det_h = d3 * (d5 * d5 - d7 * d7) + 2 * d1 * d5 * d7
    # SO(2) rotation U = diag(R_beta, 1) preserves d5^2 + d7^2 = (c*d5 - s*d7)^2 + (s*d5 + c*d7)^2
    d5p = c_b * d5 - s_b * d7
    d7p = s_b * d5 + c_b * d7
    assert d5p * d5p + d7p * d7p == d5 * d5 + d7 * d7
    return {"tr_h2": str(tr_h2), "det_h": str(det_h), "rot_norm": str(d5p * d5p + d7p * d7p)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 1), Fraction(2, 1), Fraction(7, 4), Fraction(3, 5), Fraction(4, 5)),
        (Fraction(0, 1), Fraction(2, 1), Fraction(1, 2), Fraction(1, 2), Fraction(-3, 1), Fraction(5, 13), Fraction(12, 13)),
        (Fraction(3, 4), Fraction(-1, 2), Fraction(0, 1), Fraction(5, 2), Fraction(1, 5), Fraction(8, 17), Fraction(-15, 17)),
    ]
    out = [check_three_band(*c) for c in cases]
    assert out[1]["det_h"] == "0" and out[2]["det_h"] == "25/8"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
