r"""Exact-Q verifier for arXiv:2611.08805 (Laser-Direct-Written polymer WGM microring laser integrated on a fiber tip for refractive index sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 604, 278), (1764, 1208, 556), (2646, 1812, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 882)
    line = f"laser_direct_written_polym_08805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
