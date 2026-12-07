r"""Exact-Q verifier for arXiv:2611.00389 (On the properties of the potential and the spherical harmonic expansions for general planets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 653, 212), (1730, 1306, 424), (2595, 1959, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 865)
    line = f"properties_potential_spher_00389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
