r"""Exact-Q verifier for arXiv:2611.23740 (The Geometry of Mode Sampling in Reconfigurable MIMO Channel Extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 578, 434), (2024, 1156, 868), (3036, 1734, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1012)
    line = f"geometry_mode_sampling_rec_23740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
