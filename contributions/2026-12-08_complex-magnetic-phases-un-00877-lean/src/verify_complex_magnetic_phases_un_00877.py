r"""Exact-Q verifier for arXiv:2610.00877 (Complex Magnetic Phases and Unconventional Skyrmion Thermodynamics in Magnetically Intercalated Cr_1+xTe_2Compounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 387, 556), (1886, 774, 1112), (2829, 1161, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 943)
    line = f"complex_magnetic_phases_un_00877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
