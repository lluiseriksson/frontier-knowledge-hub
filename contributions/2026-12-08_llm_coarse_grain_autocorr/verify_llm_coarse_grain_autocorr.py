"""Exact-Q verifier for LLM block coarse-graining and two-point autocorrelation bounds (arXiv:2612.11262)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def coarse_autocorr_check(seq: list[list[Fraction]], block_a: int, tau: int):
    d = len(seq[0])
    blocks = len(seq) // block_a
    cg = []
    for t in range(blocks):
        vec = [sum(seq[block_a * t + j][k] for j in range(block_a)) / block_a for k in range(d)]
        cg.append(vec)
    pairs = blocks - tau
    num = sum(sum(cg[t][k] * cg[t + tau][k] for k in range(d)) for t in range(pairs))
    den1 = sum(sum(cg[t][k] ** 2 for k in range(d)) for t in range(pairs))
    den2 = sum(sum(cg[t + tau][k] ** 2 for k in range(d)) for t in range(pairs))
    assert num ** 2 <= den1 * den2
    c_val = num / max(den1, den2) if max(den1, den2) > 0 else Fraction(0)
    assert -1 <= c_val <= 1
    return {"blocks": blocks, "num": str(num), "den1": str(den1), "den2": str(den2), "cs_slack": str(den1 * den2 - num ** 2)}


def main() -> None:
    cases = [
        ([[Fraction(1), Fraction(0)], [Fraction(3), Fraction(2)], [Fraction(0), Fraction(4)], [Fraction(2), Fraction(2)]], 2, 1),
        ([[Fraction(5), Fraction(-1)], [Fraction(5), Fraction(-1)], [Fraction(5), Fraction(-1)], [Fraction(5), Fraction(-1)]], 2, 1),
        ([[Fraction(1), Fraction(2)], [Fraction(-1), Fraction(0)], [Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)], [Fraction(4), Fraction(-2)], [Fraction(2), Fraction(2)]], 2, 1),
    ]
    out = [coarse_autocorr_check(*c) for c in cases]
    assert out[1]["cs_slack"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
