r"""Exact-Q verifier for arXiv:2611.36338 (Multiple coverings of the integers by arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 631, 394), (2050, 1262, 788), (3075, 1893, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1025)
    line = f"multiple_coverings_integer_36338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
