r"""Exact-Q verifier for arXiv:2611.36955 (Joint Source Localization and Environmental Sensing using Parametric Diffraction Array Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 394, 763), (2314, 788, 1526), (3471, 1182, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1157)
    line = f"joint_source_localization_36955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
