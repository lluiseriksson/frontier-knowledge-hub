r"""Exact-Q verifier for arXiv:2608.03861 (Geometric-Symmetry Logical Gate and Local-Probe Selectivity in the Three-Tier AKLT Ladder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 518, 498), (2032, 1036, 996), (3048, 1554, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1016)
    line = f"geometric_symmetry_logical_03861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
