#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02310 (Symbolic Category Entropy order sensitivity)."""
import hashlib
from fractions import Fraction

def transitions(seq):
    return sum(1 for a, b in zip(seq, seq[1:]) if a != b)

def collision_conc(counts):
    tot = sum(counts)
    return sum(Fraction(c, tot) ** 2 for c in counts)

def main() -> None:
    m = 6
    block = ["A"] * m + ["B"] * m
    alt = ["A", "B"] * m
    # Identical unigram bag-of-words
    assert block.count("A") == alt.count("A") == m
    assert block.count("B") == alt.count("B") == m
    # Order-sensitive transitions strictly separate them
    t_block = transitions(block)
    t_alt = transitions(alt)
    assert t_block == 1 and t_alt == 2 * m - 1 and t_block < t_alt
    # 3-category motif collision concentration >= 1/3
    for a, b, c in [(4, 4, 4), (10, 1, 1), (6, 4, 2), (7, 5, 0)]:
        cc = collision_conc([a, b, c])
        assert cc >= Fraction(1, 3)
        if a == b == c:
            assert cc == Fraction(1, 3)
    lines = [f"t_block={t_block} t_alt={t_alt} conc_unif={collision_conc([4,4,4])} conc_peaked={collision_conc([10,1,1])}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
