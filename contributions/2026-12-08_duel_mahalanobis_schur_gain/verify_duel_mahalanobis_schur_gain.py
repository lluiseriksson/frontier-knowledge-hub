"""Exact-Q verifier for DUEL 2D Mahalanobis Schur-complement gain decomposition D_{S union {f}} = D_S + m_p(f|S) (arXiv:2612.11147)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def duel_schur_check(s_ss: Fraction, s_fs: Fraction, s_ff: Fraction, d_ps: Fraction, d_pf: Fraction):
    det2 = s_ss * s_ff - s_fs * s_fs
    assert s_ss > 0 and det2 > 0
    mah_s = (d_ps * d_ps) / s_ss
    c_num = d_pf - (s_fs / s_ss) * d_ps
    schur = s_ff - (s_fs * s_fs) / s_ss
    gain_f = (c_num * c_num) / schur
    assert schur * s_ss == det2 and gain_f >= 0
    mah_2 = (s_ff * d_ps * d_ps - 2 * s_fs * d_ps * d_pf + s_ss * d_pf * d_pf) / det2
    assert mah_s + gain_f == mah_2
    return {"mah_s": str(mah_s), "gain_f": str(gain_f), "mah_2": str(mah_2)}


def main() -> None:
    cases = [
        (Fraction(4, 1), Fraction(2, 1), Fraction(5, 1), Fraction(6, 1), Fraction(3, 1)),
        (Fraction(3, 1), Fraction(0, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)),
        (Fraction(5, 2), Fraction(-1, 1), Fraction(3, 1), Fraction(2, 1), Fraction(2, 1)),
    ]
    out = [duel_schur_check(*c) for c in cases]
    assert out[0]["gain_f"] == "0" and out[1]["gain_f"] == "8"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
