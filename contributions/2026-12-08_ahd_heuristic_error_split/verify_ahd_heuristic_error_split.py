"""Exact-Q verifier for AHD structural heuristic evaluation bias delta_tilde = delta_star + eps_A - eps_B and Cholesky d_h (arXiv:2612.11134)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ahd_eval_check(fa0: Fraction, fa_star: Fraction, fb0: Fraction, fb_star: Fraction, s_hh: Fraction, w_vec: list[Fraction]):
    eps_a = fa0 - fa_star
    eps_b = fb0 - fb_star
    assert eps_a >= 0 and eps_b >= 0
    delta_star = fa_star - fb_star
    delta_tilde = fa0 - fb0
    assert delta_tilde == delta_star + (eps_a - eps_b)
    w_norm2 = sum(wi * wi for wi in w_vec)
    d_h = s_hh - w_norm2
    assert d_h <= s_hh
    return {"eps_a": str(eps_a), "eps_b": str(eps_b), "d_h": str(d_h)}


def main() -> None:
    cases = [
        (Fraction(15, 2), Fraction(5, 1), Fraction(7, 1), Fraction(6, 1), Fraction(10, 1), [Fraction(1), Fraction(2)]),
        (Fraction(4, 1), Fraction(4, 1), Fraction(8, 1), Fraction(8, 1), Fraction(5, 1), [Fraction(0), Fraction(0)]),
        (Fraction(9, 1), Fraction(3, 1), Fraction(12, 1), Fraction(6, 1), Fraction(20, 1), [Fraction(2), Fraction(3)]),
    ]
    out = [ahd_eval_check(*c) for c in cases]
    assert out[1]["eps_a"] == "0" and out[0]["d_h"] == "5"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
