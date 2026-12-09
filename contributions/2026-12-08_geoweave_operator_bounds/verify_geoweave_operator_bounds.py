"""Exact-Q verifier for GeoWeave preconditioner M(h) = 1/20 + 19/(20(h + 1)) spectral sandwich and Schur precision (arXiv:2612.11123)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def geoweave_check(h_eig: Fraction, a_s: Fraction, b_s: Fraction, c_s: Fraction):
    assert h_eig >= 0 and c_s > 0
    m_eig = Fraction(1, 20) + Fraction(19, 20) / (h_eig + 1)
    assert m_eig == (h_eig + 20) / (20 * (h_eig + 1))
    assert Fraction(1, 20) < m_eig <= 1
    h_schur = a_s - (b_s * b_s) / c_s
    assert c_s * h_schur == a_s * c_s - b_s * b_s
    return {"m_eig": str(m_eig), "slack_top": str(1 - m_eig), "h_schur": str(h_schur)}


def main() -> None:
    cases = [
        (Fraction(0, 1), Fraction(4, 1), Fraction(2, 1), Fraction(2, 1)),
        (Fraction(1, 1), Fraction(5, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(19, 1), Fraction(6, 1), Fraction(0, 1), Fraction(3, 1)),
    ]
    out = [geoweave_check(*c) for c in cases]
    assert out[0]["m_eig"] == "1" and out[2]["m_eig"] == "39/400"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
