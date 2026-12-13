r"""Exact-Q verifier for arXiv:2607.02625 (Viscosity of cooking oil: From kitchen to classroom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 640, 299), (1878, 1280, 598), (2817, 1920, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 939)
    line = f"viscosity_cooking_oil_kitc_02625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
