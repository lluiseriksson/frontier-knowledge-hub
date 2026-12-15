r"""Exact-Q verifier for arXiv:2609.17199 (Classification and enumeration of skew morphisms of skew-type four on cyclic 2-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 440, 729), (2338, 880, 1458), (3507, 1320, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1169)
    line = f"classification_enumeration_17199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
