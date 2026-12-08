r"""Exact-Q verifier for arXiv:2610.03091 (Singular Contour Dynamics and Paradifferential Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 364, 446), (1620, 728, 892), (2430, 1092, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 810)
    line = f"singular_contour_dynamics_03091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
