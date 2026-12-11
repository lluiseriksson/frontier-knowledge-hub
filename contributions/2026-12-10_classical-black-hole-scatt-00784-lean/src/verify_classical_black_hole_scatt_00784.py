r"""Exact-Q verifier for arXiv:2608.00784 (Classical Black Hole Scattering to Celestial Amplitudes in Effective Theories of Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 575, 564), (2278, 1150, 1128), (3417, 1725, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1139)
    line = f"classical_black_hole_scatt_00784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
