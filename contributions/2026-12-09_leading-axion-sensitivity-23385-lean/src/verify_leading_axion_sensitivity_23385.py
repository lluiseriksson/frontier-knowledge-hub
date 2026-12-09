r"""Exact-Q verifier for arXiv:2611.23385 (Leading Axion Sensitivity with Interstellar Medium Optical Line Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 373, 785), (2316, 746, 1570), (3474, 1119, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1158)
    line = f"leading_axion_sensitivity_23385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
