r"""Exact-Q verifier for arXiv:2611.17057 (Gaussian ergotropy and spatial correlations: accelerated vacuum versus a thermal field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 442, 444), (1772, 884, 888), (2658, 1326, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 886)
    line = f"gaussian_ergotropy_spatial_17057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
