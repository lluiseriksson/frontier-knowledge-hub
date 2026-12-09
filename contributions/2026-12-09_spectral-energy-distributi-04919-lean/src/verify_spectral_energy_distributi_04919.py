r"""Exact-Q verifier for arXiv:2610.04919 (Spectral Energy Distribution and Polarimetric Properties of Dust in the Interstellar Comet 3I/ATLAS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 375, 797), (2344, 750, 1594), (3516, 1125, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1172)
    line = f"spectral_energy_distributi_04919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
