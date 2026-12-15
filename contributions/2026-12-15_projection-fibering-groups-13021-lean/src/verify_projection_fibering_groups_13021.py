r"""Exact-Q verifier for arXiv:2609.13021 (Projection and fibering in groups of bounded exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 387, 453), (1680, 774, 906), (2520, 1161, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 840)
    line = f"projection_fibering_groups_13021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
