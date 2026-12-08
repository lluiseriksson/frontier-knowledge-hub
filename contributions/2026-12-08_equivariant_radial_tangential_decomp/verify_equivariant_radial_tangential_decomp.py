"""Exact-Q verifier for O(3)-equivariant radial-tangential decomposition A(r) = alpha P^|| + beta P^perp (arXiv:2612.11198)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(u, v))


def radial_tan_check(r: list[Fraction], alpha: Fraction, beta: Fraction, v: list[Fraction]):
    r2 = dot(r, r)
    assert r2 > 0
    coeff = dot(r, v) / r2
    v_par = [coeff * ri for ri in r]
    v_perp = [vi - vpi for vi, vpi in zip(v, v_par)]
    assert dot(r, v_perp) == 0
    a_v = [alpha * vp + beta * vt for vp, vt in zip(v_par, v_perp)]
    norm_av = dot(a_v, a_v)
    expected = (alpha ** 2) * dot(v_par, v_par) + (beta ** 2) * dot(v_perp, v_perp)
    assert norm_av == expected
    return {"norm_av": str(norm_av), "par_sq": str(dot(v_par, v_par)), "perp_sq": str(dot(v_perp, v_perp))}


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(2), Fraction(2)], Fraction(3, 2), Fraction(-1, 2), [Fraction(5), Fraction(-1), Fraction(4)]),
        ([Fraction(0), Fraction(3), Fraction(4)], Fraction(2), Fraction(5), [Fraction(0), Fraction(6), Fraction(8)]),
        ([Fraction(1), Fraction(0), Fraction(0)], Fraction(4), Fraction(7), [Fraction(0), Fraction(3), Fraction(4)]),
    ]
    out = [radial_tan_check(*c) for c in cases]
    assert out[1]["perp_sq"] == "0" and out[2]["par_sq"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
