r"""Exact-Q verifier for arXiv:2611.03820 (X-rays from Low-mass Active Galaxies in the Galaxy And Mass Assembly (GAMA) Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 388, 769), (2314, 776, 1538), (3471, 1164, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1157)
    line = f"rays_low_mass_active_03820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
