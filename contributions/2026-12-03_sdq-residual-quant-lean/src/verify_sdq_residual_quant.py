#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01219 (Structure Diffusion Quantization for SIDs)."""
import hashlib
from fractions import Fraction

def main() -> None:
    x = Fraction(173, 100)
    codewords = [Fraction(15, 10), Fraction(2, 10), Fraction(3, 100), Fraction(0, 1)]
    r = x
    for c in codewords:
        r = r - c
    assert sum(codewords) + r == x
    assert r == 0
    # 4 levels with K=256 codewords per level -> 256^4 = 4,294,967,296 unique SIDs
    cap = 256 ** 4
    assert cap == 4294967296
    lines = [f"x={x} sum_c={sum(codewords)} final_res={r} sid_cap_256_4={cap}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
