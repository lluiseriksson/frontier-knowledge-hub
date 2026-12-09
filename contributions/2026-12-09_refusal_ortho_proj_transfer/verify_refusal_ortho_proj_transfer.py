"""Exact-Q verifier for arXiv:2612.11053 (Gram-Schmidt refusal orthogonal projection & norm split)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ortho_refusal(v: list[Fraction], r_self: list[Fraction]) -> dict[str, str]:
    assert len(v) == len(r_self) >= 2
    norm_r_sq = sum(x * x for x in r_self)
    assert norm_r_sq > 0
    dot_vr = sum(a * b for a, b in zip(v, r_self))
    u_perp = [vi - (dot_vr / norm_r_sq) * ri for vi, ri in zip(v, r_self)]
    assert sum(ui * ri for ui, ri in zip(u_perp, r_self)) == 0
    norm_v_sq = sum(vi * vi for vi in v)
    norm_u_sq = sum(ui * ui for ui in u_perp)
    proj_sq = (dot_vr * dot_vr) / norm_r_sq
    assert norm_u_sq + proj_sq == norm_v_sq
    return {"norm_v_sq": str(norm_v_sq), "norm_u_sq": str(norm_u_sq), "proj_sq": str(proj_sq)}


def main() -> None:
    cases = [
        ([Fraction(3, 1), Fraction(4, 1)], [Fraction(1, 1), Fraction(0, 1)]),
        ([Fraction(5, 2), Fraction(1, 2), Fraction(-1, 1)], [Fraction(1, 1), Fraction(1, 1), Fraction(2, 1)]),
        ([Fraction(2, 3), Fraction(4, 3)], [Fraction(-2, 1), Fraction(1, 1)]),
    ]
    out = [check_ortho_refusal(*c) for c in cases]
    assert out[0]["norm_u_sq"] == "16" and out[0]["proj_sq"] == "9"
    assert out[2]["proj_sq"] == "0" and out[2]["norm_u_sq"] == out[2]["norm_v_sq"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
