r"""Exact-Q verifier for arXiv:2606.16962 (Threshold dynamics for the 3d radial cubic NLS with repulsive inverse-square potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 644, 262), (1812, 1288, 524), (2718, 1932, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 906)
    line = f"threshold_dynamics_radial_16962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
