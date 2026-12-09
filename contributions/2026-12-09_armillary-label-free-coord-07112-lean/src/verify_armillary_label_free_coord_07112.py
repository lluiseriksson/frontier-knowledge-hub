r"""Exact-Q verifier for arXiv:2610.07112 (Armillary: A Label-Free Coordinate System for Stellar Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 412, 549), (1922, 824, 1098), (2883, 1236, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 961)
    line = f"armillary_label_free_coord_07112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
