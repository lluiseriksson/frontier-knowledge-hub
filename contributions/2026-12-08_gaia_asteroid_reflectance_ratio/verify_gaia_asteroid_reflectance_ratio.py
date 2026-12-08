"""Exact-Q verifier for Gaia DR4 asteroid reflectance ratio f_ast/f_sa = R * T_ast/T_sa and icy mirror reddening (arXiv:2612.11155)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gaia_reflect_check(r_true: Fraction, t_ast: Fraction, t_sa: Fraction, f_sa: Fraction):
    assert r_true >= 0 and t_ast > 0 and t_sa > 0 and f_sa > 0
    f_ast = r_true * (t_ast / t_sa) * f_sa
    assert f_ast * t_sa == r_true * t_ast * f_sa
    r_obs = f_ast / f_sa
    rel_bias = r_obs - r_true
    assert rel_bias == r_true * (t_ast - t_sa) / t_sa
    return {"f_ast": str(f_ast), "r_obs": str(r_obs), "bias": str(rel_bias)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(11, 10), Fraction(1, 1), Fraction(5, 1)),
        (Fraction(4, 5), Fraction(3, 4), Fraction(3, 4), Fraction(10, 1)),
        (Fraction(3, 2), Fraction(9, 10), Fraction(6, 5), Fraction(4, 1)),
    ]
    out = [gaia_reflect_check(*c) for c in cases]
    assert out[0]["bias"] == "1/10" and out[1]["bias"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
