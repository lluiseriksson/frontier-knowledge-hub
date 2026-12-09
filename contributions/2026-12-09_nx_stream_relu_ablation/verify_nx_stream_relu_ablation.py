"""Exact-Q verifier for arXiv:2612.11013 (NXDirection ReLU residual stream ablation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def check_nx_ablation(h: list[Fraction], d: list[Fraction], alpha: Fraction) -> dict[str, str]:
    assert len(h) == len(d) and alpha >= 0
    d_sq = dot(d, d)
    assert d_sq > 0
    hd = dot(h, d)
    gate = max(Fraction(0, 1), hd)
    h_new = [hi - alpha * (gate / d_sq) * di for hi, di in zip(h, d)]
    hd_new = dot(h_new, d)
    assert hd_new == hd - alpha * gate
    if alpha == 1:
        if hd >= 0:
            assert hd_new == 0
        else:
            assert h_new == h and hd_new == hd
    if Fraction(0, 1) <= alpha <= Fraction(2, 1):
        assert dot(h_new, h_new) <= dot(h, h)
    return {"hd": str(hd), "hd_new": str(hd_new), "norm_sq_new": str(dot(h_new, h_new))}


def main() -> None:
    cases = [
        ([Fraction(3, 1), Fraction(4, 1), Fraction(-1, 1)], [Fraction(1, 1), Fraction(2, 1), Fraction(0, 1)], Fraction(1, 1)),
        ([Fraction(-2, 1), Fraction(1, 1), Fraction(3, 1)], [Fraction(3, 1), Fraction(1, 1), Fraction(0, 1)], Fraction(1, 1)),
        ([Fraction(5, 2), Fraction(1, 2), Fraction(1, 1)], [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], Fraction(1, 2)),
    ]
    out = [check_nx_ablation(*c) for c in cases]
    assert out[0]["hd_new"] == "0" and out[1]["hd_new"] == out[1]["hd"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
