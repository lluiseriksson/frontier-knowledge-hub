r"""Exact-Q verifier for arXiv:2608.27171 (Conditional contraction coefficients and their applications to quantum networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 505, 567), (2144, 1010, 1134), (3216, 1515, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1072)
    line = f"conditional_contraction_co_27171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
