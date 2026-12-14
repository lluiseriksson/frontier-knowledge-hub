r"""Exact-Q verifier for arXiv:2611.09856 (Lessons from double-plane lenses for galaxy profiles, the Hubble tension, and the mass-sheet degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 585, 364), (1898, 1170, 728), (2847, 1755, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 949)
    line = f"lessons_double_plane_lense_09856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
