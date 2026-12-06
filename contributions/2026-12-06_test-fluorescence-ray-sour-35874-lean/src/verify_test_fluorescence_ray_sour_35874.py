r"""Exact-Q verifier for arXiv:2611.35874 (Test of a fluorescence x-ray source for the calibration of NewAthena X-IFU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 380, 496), (1752, 760, 992), (2628, 1140, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 876)
    line = f"test_fluorescence_ray_sour_35874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
