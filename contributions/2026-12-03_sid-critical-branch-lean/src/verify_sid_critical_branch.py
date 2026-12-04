#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01649 (Critical-Branch Preference Optimization on SIDs)."""
import hashlib
from fractions import Fraction

def main() -> None:
    shared_prefix = [Fraction(-12, 10), Fraction(-8, 10)]
    pos_suffix = [Fraction(-3, 10), Fraction(-2, 10)]
    neg_suffix = [Fraction(-9, 10), Fraction(-7, 10)]
    full_margin = sum(shared_prefix + pos_suffix) - sum(shared_prefix + neg_suffix)
    crit_margin = sum(pos_suffix) - sum(neg_suffix)
    assert full_margin == crit_margin == Fraction(11, 10)
    # Invariance under arbitrary shift to shared prefix log-probs
    alt_prefix = [Fraction(-50, 10), Fraction(-1, 10), Fraction(-3, 10)]
    alt_margin = sum(alt_prefix + pos_suffix) - sum(alt_prefix + neg_suffix)
    assert alt_margin == crit_margin
    lines = [f"full_margin={full_margin} crit_margin={crit_margin} alt_margin={alt_margin}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
