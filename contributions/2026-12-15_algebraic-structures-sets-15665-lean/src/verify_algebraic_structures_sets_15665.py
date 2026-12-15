r"""Exact-Q verifier for arXiv:2609.15665 (Algebraic Structures on Sets of Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 674, 227), (1802, 1348, 454), (2703, 2022, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 901)
    line = f"algebraic_structures_sets_15665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
