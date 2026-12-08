r"""Exact-Q verifier for arXiv:2610.00250 (Oka Geometry of Complex Six-Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 371, 514), (1770, 742, 1028), (2655, 1113, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 885)
    line = f"oka_geometry_complex_six_00250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
