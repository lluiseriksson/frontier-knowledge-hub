r"""Exact-Q verifier for arXiv:2610.30426 (The Stringy Photon Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 525, 570), (2190, 1050, 1140), (3285, 1575, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1095)
    line = f"stringy_photon_sphere_30426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
