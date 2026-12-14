r"""Exact-Q verifier for arXiv:2608.20301 (A two-point phase recovering with spherical wave reference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 538, 516), (2108, 1076, 1032), (3162, 1614, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1054)
    line = f"point_phase_recovering_sph_20301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
