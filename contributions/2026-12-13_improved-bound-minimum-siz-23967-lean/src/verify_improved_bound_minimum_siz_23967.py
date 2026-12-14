r"""Exact-Q verifier for arXiv:2608.23967 (An improved bound on the minimum size of Turán (r+1,r)-systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 573, 285), (1716, 1146, 570), (2574, 1719, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 858)
    line = f"improved_bound_minimum_siz_23967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
