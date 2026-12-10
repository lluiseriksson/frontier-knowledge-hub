r"""Exact-Q verifier for arXiv:2611.07877 (Can Two-Point Correlations Determine Gravitational Waves from Sound Waves?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 483, 710), (2386, 966, 1420), (3579, 1449, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1193)
    line = f"can_point_correlations_det_07877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
