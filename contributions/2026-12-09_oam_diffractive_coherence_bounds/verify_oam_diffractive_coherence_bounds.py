"""Exact-Q verifier for arXiv:2612.11110 (partial-coherence ensemble OAM intensity gap)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_oam_ensemble(u_re: list[Fraction], u_im: list[Fraction]) -> dict[str, str]:
    m = len(u_re)
    assert m == len(u_im) and m >= 2
    avg_power = sum(x * x + y * y for x, y in zip(u_re, u_im)) / m
    mean_re = sum(u_re) / m
    mean_im = sum(u_im) / m
    coh_power = mean_re * mean_re + mean_im * mean_im
    var_gap = sum((x - mean_re) ** 2 + (y - mean_im) ** 2 for x, y in zip(u_re, u_im)) / m
    assert avg_power - coh_power == var_gap
    assert var_gap >= 0
    return {
        "m": str(m),
        "avg_power": str(avg_power),
        "coh_power": str(coh_power),
        "var_gap": str(var_gap),
    }


def main() -> None:
    cases = [
        ([Fraction(3, 2), Fraction(1, 2)], [Fraction(1, 4), Fraction(-1, 4)]),
        ([Fraction(2, 3), Fraction(1, 3), Fraction(1, 1)], [Fraction(1, 2), Fraction(-1, 2), Fraction(0, 1)]),
        ([Fraction(5, 4), Fraction(5, 4)], [Fraction(-1, 3), Fraction(-1, 3)]),
    ]
    out = [check_oam_ensemble(*c) for c in cases]
    assert out[0]["var_gap"] == "5/16"
    assert out[2]["var_gap"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
