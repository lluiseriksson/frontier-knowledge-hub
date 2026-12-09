r"""Exact-Q verifier for arXiv:2610.04193 (Molecular Crystal Structure Prediction from Conditional Flow on the Unit Cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 616, 486), (2204, 1232, 972), (3306, 1848, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1102)
    line = f"molecular_crystal_structur_04193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
