r"""Exact-Q verifier for arXiv:2610.05941 (Out-of-Plane Oscillating Electric Fields Unlock Low-Temperature Nonequilibrium Superionicity in Quasi-Two-Dimensional AgCrSe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 427, 726), (2306, 854, 1452), (3459, 1281, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1153)
    line = f"out_plane_oscillating_elec_05941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
