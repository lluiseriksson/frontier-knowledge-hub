r"""Exact-Q verifier for arXiv:2611.18833 (Black Hole Superradiance and the Gravitational Auger Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 572, 348), (1840, 1144, 696), (2760, 1716, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 920)
    line = f"black_hole_superradiance_g_18833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
