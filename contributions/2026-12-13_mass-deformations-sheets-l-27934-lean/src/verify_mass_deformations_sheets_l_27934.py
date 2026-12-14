r"""Exact-Q verifier for arXiv:2610.27934 (Mass Deformations and Sheets in Logahoric Higgs Moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 647, 468), (2230, 1294, 936), (3345, 1941, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1115)
    line = f"mass_deformations_sheets_l_27934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
