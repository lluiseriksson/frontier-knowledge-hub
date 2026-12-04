#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01429 (Yuanbao-Reranker v1.5 joint 3-axis pruning)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Base: 28 layers, 8 GQA groups, FFN width 11008; Pruned: 18 layers, 6 groups, FFN 7168
    a, b = 1024, 3
    c_base = 28 * (a * 8 + b * 11008)
    c_pruned = 18 * (a * 6 + b * 7168)
    assert c_pruned < c_base
    retain_ratio = Fraction(c_pruned, c_base)
    speedup = Fraction(c_base, c_pruned)
    assert retain_ratio < Fraction(1, 2)
    lines = [f"c_base={c_base} c_pruned={c_pruned} retain={retain_ratio} speedup={speedup}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
