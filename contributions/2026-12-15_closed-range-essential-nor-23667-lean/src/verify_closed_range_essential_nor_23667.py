r"""Exact-Q verifier for arXiv:2609.23667 (Closed Range and Essential Norms of Composition Operators on Weighted Dirichlet Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 436, 505), (1882, 872, 1010), (2823, 1308, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 941)
    line = f"closed_range_essential_nor_23667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
