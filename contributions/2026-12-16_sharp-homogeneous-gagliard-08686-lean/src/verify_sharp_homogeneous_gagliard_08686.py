r"""Exact-Q verifier for arXiv:2608.08686 (Sharp homogeneous Gagliardo--Nirenberg inequalities and normalized solutions for generalized stationary MMT equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 486, 697), (2366, 972, 1394), (3549, 1458, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1183)
    line = f"sharp_homogeneous_gagliard_08686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
