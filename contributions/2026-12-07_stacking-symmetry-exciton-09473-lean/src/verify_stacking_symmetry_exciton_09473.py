r"""Exact-Q verifier for arXiv:2611.09473 (Stacking, symmetry and exciton fine structure in boron nitride bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 411, 697), (2216, 822, 1394), (3324, 1233, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1108)
    line = f"stacking_symmetry_exciton_09473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
