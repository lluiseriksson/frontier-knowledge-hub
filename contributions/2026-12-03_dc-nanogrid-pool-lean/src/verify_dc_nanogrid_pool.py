#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00838 (Off-grid DC nanogrid energy pooling)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # 3 households: net deficits d_i - g_i (negative = surplus)
    gen = [Fraction(6, 1), Fraction(2, 1), Fraction(5, 1)]
    dem = [Fraction(3, 1), Fraction(5, 1), Fraction(4, 1)]
    iso_deficit = sum(max(Fraction(0, 1), d - g) for g, d in zip(gen, dem))
    pooled_deficit = max(Fraction(0, 1), sum(dem) - sum(gen))
    assert iso_deficit == Fraction(3, 1)
    assert pooled_deficit == Fraction(0, 1)
    assert pooled_deficit < iso_deficit
    # Zero-sum trades: H1 exports 2 to H2, H3 exports 1 to H2
    trades = [Fraction(-2, 1), Fraction(3, 1), Fraction(-1, 1)]
    assert sum(trades) == 0
    post_bal = [g - d + t for g, d, t in zip(gen, dem, trades)]
    assert all(b >= 0 for b in post_bal)
    lines = [f"iso_deficit={iso_deficit} pooled_deficit={pooled_deficit} post_bal={post_bal}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
