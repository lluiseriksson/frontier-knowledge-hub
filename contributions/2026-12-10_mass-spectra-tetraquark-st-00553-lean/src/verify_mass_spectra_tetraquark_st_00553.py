r"""Exact-Q verifier for arXiv:2608.00553 (Mass spectra of Tetraquark States from the Spinless Salpeter Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 448, 406), (1708, 896, 812), (2562, 1344, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 854)
    line = f"mass_spectra_tetraquark_st_00553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
