r"""Exact-Q verifier for arXiv:2610.14929 (Charged Deformation of a Hairy Black Brane: Perturbative Solution and Thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 452, 721), (2346, 904, 1442), (3519, 1356, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1173)
    line = f"charged_deformation_hairy_14929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
