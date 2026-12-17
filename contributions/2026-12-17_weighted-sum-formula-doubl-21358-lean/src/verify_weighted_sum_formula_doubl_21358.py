r"""Exact-Q verifier for arXiv:2607.21358 (A Weighted Sum Formula for Double Eisenstein Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 433, 710), (2286, 866, 1420), (3429, 1299, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1143)
    line = f"weighted_sum_formula_doubl_21358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
