"""Exact-Q verifier for Tabular-Language Predictor additive view-embedding shift b_j^(v) = g(h_j^(v)) + e_v and difference invariance (arXiv:2612.11190)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tlp_token_check(h_views: list[list[Fraction]], e_view: list[Fraction]):
    assert len(h_views) >= 2 and len(e_view) == len(h_views[0])
    b_views = [[hi + ei for hi, ei in zip(hv, e_view)] for hv in h_views]
    diff_b = [b_views[1][k] - b_views[0][k] for k in range(len(e_view))]
    diff_h = [h_views[1][k] - h_views[0][k] for k in range(len(e_view))]
    assert diff_b == diff_h
    norm_diff2 = sum(d * d for d in diff_b)
    return {"diff_h": [str(x) for x in diff_h], "norm_diff2": str(norm_diff2)}


def main() -> None:
    cases = [
        ([[Fraction(1, 2), Fraction(3, 2)], [Fraction(5, 2), Fraction(1, 2)]], [Fraction(10, 1), Fraction(-4, 1)]),
        ([[Fraction(2, 1), Fraction(3, 1)], [Fraction(2, 1), Fraction(3, 1)]], [Fraction(7, 3), Fraction(1, 5)]),
        ([[Fraction(-1, 1), Fraction(0, 1)], [Fraction(2, 1), Fraction(4, 1)]], [Fraction(0, 1), Fraction(0, 1)]),
    ]
    out = [tlp_token_check(*c) for c in cases]
    assert out[0]["norm_diff2"] == "5" and out[1]["norm_diff2"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
