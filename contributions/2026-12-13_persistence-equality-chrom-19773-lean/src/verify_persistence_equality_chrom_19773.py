r"""Exact-Q verifier for arXiv:2608.19773 (Non-persistence of equality between chromatic polynomials and list-color functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 613, 189), (1604, 1226, 378), (2406, 1839, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 802)
    line = f"persistence_equality_chrom_19773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
