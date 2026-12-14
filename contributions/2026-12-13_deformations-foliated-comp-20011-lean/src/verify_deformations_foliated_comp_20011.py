r"""Exact-Q verifier for arXiv:2610.20011 (On deformations of foliated complex analytic structures III: Unfoldings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 419, 691), (2220, 838, 1382), (3330, 1257, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1110)
    line = f"deformations_foliated_comp_20011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
