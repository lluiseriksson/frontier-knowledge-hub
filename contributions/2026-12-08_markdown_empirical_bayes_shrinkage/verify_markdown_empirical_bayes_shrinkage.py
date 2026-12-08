"""Exact-Q verifier for empirical Bayes shrinkage r_j in (0, 1] and V_adj >= 0 Schur identity (arXiv:2612.11213)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def markdown_check(vp: Fraction, ve: Fraction, t_len: int, a: Fraction, cov_ms: Fraction, vt: Fraction):
    r_j = vp / (vp + ve / t_len)
    assert 0 < r_j <= 1
    assert r_j == (t_len * vp) / (t_len * vp + ve)
    assert cov_ms ** 2 <= vp * vt
    v_adj = vp + 2 * a * cov_ms + (a ** 2) * vt
    assert v_adj >= 0
    assert vt * v_adj == (vt * a + cov_ms) ** 2 + (vt * vp - cov_ms ** 2)
    return {"r_j": str(r_j), "v_adj": str(v_adj)}


def main() -> None:
    cases = [
        (Fraction(9, 10), Fraction(3, 5), 6, Fraction(-1, 2), Fraction(3, 10), Fraction(1, 2)),
        (Fraction(4, 1), Fraction(0, 1), 3, Fraction(1, 3), Fraction(0, 1), Fraction(2, 1)),
        (Fraction(2, 1), Fraction(1, 2), 4, Fraction(-2, 1), Fraction(2, 1), Fraction(2, 1)),
    ]
    out = [markdown_check(*c) for c in cases]
    assert out[1]["r_j"] == "1" and out[2]["v_adj"] == "2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
