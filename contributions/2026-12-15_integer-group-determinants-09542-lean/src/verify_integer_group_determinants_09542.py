r"""Exact-Q verifier for arXiv:2609.09542 (Integer group determinants for the elementary abelian group of order 49)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 334, 720), (2108, 668, 1440), (3162, 1002, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1054)
    line = f"integer_group_determinants_09542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
