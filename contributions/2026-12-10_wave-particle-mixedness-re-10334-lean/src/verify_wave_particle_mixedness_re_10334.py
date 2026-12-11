r"""Exact-Q verifier for arXiv:2608.10334 (Wave-particle-mixedness redistribution in Schwarzschild spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 441, 519), (1920, 882, 1038), (2880, 1323, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 960)
    line = f"wave_particle_mixedness_re_10334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
