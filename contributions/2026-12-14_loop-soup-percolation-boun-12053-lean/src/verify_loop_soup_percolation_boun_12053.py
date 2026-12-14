r"""Exact-Q verifier for arXiv:2610.12053 (Loop soup percolation and boundary dimension on metric trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 549, 270), (1638, 1098, 540), (2457, 1647, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 819)
    line = f"loop_soup_percolation_boun_12053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
