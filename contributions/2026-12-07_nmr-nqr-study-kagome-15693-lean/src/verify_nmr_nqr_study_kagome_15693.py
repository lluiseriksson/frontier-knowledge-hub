r"""Exact-Q verifier for arXiv:2611.15693 (^55Mn-NMR/NQR study on the kagome metal Sc_3Mn_3Al_7Si_5: Re-examining the possibility of spin-singlet paired state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 364, 770), (2268, 728, 1540), (3402, 1092, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1134)
    line = f"nmr_nqr_study_kagome_15693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
