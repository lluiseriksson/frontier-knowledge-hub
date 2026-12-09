"""Exact-Q verifier for arXiv:2612.11011 (Kondo quantum dot Landauer coupling & unitary S-matrix)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_kondo_conductance(v_l: Fraction, v_r: Fraction, s_sin: Fraction, c_cos: Fraction) -> dict[str, str]:
    assert s_sin * s_sin + c_cos * c_cos == 1
    gl, gr = v_l * v_l, v_r * v_r
    assert gl > 0 and gr > 0
    alpha_lr = (4 * gl * gr) / ((gl + gr) ** 2)
    gap = Fraction(1, 1) - alpha_lr
    assert gap == ((gl - gr) ** 2) / ((gl + gr) ** 2)
    assert Fraction(0, 1) < alpha_lr <= Fraction(1, 1)
    t_sq = alpha_lr * (s_sin * s_sin)
    cos_2delta = c_cos * c_cos - s_sin * s_sin
    r_sq = (gl * gl + gr * gr + 2 * gl * gr * cos_2delta) / ((gl + gr) ** 2)
    assert r_sq + t_sq == 1
    return {"alpha_lr": str(alpha_lr), "t_sq": str(t_sq), "r_sq": str(r_sq)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(1, 1), Fraction(3, 5), Fraction(4, 5)),
        (Fraction(2, 1), Fraction(1, 1), Fraction(5, 13), Fraction(12, 13)),
        (Fraction(3, 2), Fraction(1, 2), Fraction(8, 17), Fraction(15, 17)),
    ]
    out = [check_kondo_conductance(*c) for c in cases]
    assert out[0]["alpha_lr"] == "1" and out[1]["alpha_lr"] == "16/25"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
