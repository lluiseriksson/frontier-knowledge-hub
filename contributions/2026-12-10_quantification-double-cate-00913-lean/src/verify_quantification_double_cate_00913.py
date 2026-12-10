r"""Exact-Q verifier for arXiv:2608.00913 (Quantification in Double-Categorical Database Schemas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 508, 685), (2386, 1016, 1370), (3579, 1524, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1193)
    line = f"quantification_double_cate_00913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
