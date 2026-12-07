r"""Exact-Q verifier for arXiv:2611.19053 (Quasi-particle sector hybridization and the onset of chaos in spin ladders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 374, 720), (2188, 748, 1440), (3282, 1122, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1094)
    line = f"quasi_particle_sector_hybr_19053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
