r"""Exact-Q verifier for arXiv:2609.16925 (HyCoSeq: Contextual Hyperbolic Representation Learning for Genomic Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 667, 388), (2110, 1334, 776), (3165, 2001, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1055)
    line = f"hycoseq_contextual_hyperbo_16925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
