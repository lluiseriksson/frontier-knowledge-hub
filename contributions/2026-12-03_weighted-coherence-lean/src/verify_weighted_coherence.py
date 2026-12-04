#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01863 (Weighted intra-text topic coherence)."""
import hashlib
from fractions import Fraction

def wcoh(weights, scores):
    return sum(w * s for w, s in zip(weights, scores)) / sum(weights)

def main() -> None:
    # Posterior products p_t(u)*p_t(v) and NPMI-like pair scores
    p_pairs = [(Fraction(4, 5), Fraction(3, 4)), (Fraction(1, 2), Fraction(3, 5)), (Fraction(1, 4), Fraction(2, 5))]
    weights = [a * b for a, b in p_pairs]
    scores = [Fraction(7, 10), Fraction(3, 10), Fraction(-1, 10)]
    c = wcoh(weights, scores)
    assert min(scores) <= c <= max(scores)
    shift = Fraction(1, 4)
    c_shifted = wcoh(weights, [s + shift for s in scores])
    assert c_shifted == c + shift
    lines = [f"wcoh={c} min={min(scores)} max={max(scores)} shifted={c_shifted}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
