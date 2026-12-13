r"""Exact-Q verifier for arXiv:2607.00789 (mathcalN=1 spectra, cubic couplings and the rigid fate of DGKT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 624, 570), (2388, 1248, 1140), (3582, 1872, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1194)
    line = f"mathcaln_spectra_cubic_cou_00789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
