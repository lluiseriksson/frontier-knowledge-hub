#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01224 (CCSDS 123.0-B-2 near-lossless quantizer)."""
import hashlib
from fractions import Fraction

def quant_dequant(r: int, m: int) -> int:
    step = 2 * m + 1
    if r >= 0:
        q = (r + m) // step
    else:
        q = -((-r + m) // step)
    return q * step

def main() -> None:
    lines = []
    for m in [0, 1, 2, 4, 8]:
        max_err = 0
        for r in range(-50, 51):
            r_hat = quant_dequant(r, m)
            err = abs(r - r_hat)
            assert err <= m, f"m={m}, r={r}, r_hat={r_hat}"
            if err > max_err:
                max_err = err
        assert max_err == m
        lines.append(f"m={m} step={2*m+1} max_err={max_err}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
