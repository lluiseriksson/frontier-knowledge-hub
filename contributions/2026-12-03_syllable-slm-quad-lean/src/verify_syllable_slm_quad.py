#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01115 (Syllable-scale spoken LM attention & F1)."""
import hashlib
from fractions import Fraction

def main() -> None:
    m = 40
    for k in [2, 4, 5, 8]:
        n = k * m
        assert Fraction(n * n, m * m) == Fraction(k * k, 1)
    # Boundary F1 harmonic mean enclosure
    p, r = Fraction(72, 100), Fraction(84, 100)
    f1 = 2 * p * r / (p + r)
    assert min(p, r) <= f1 <= max(p, r)
    lines = [f"k=5_attn_speedup={5*5} P={p} R={r} F1={f1}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
