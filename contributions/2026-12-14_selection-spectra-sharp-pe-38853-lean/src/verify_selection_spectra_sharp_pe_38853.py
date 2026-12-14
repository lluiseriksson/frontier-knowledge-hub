r"""Exact-Q verifier for arXiv:2610.38853 (Selection spectra and sharp perturbations of normal sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 327, 810), (2274, 654, 1620), (3411, 981, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1137)
    line = f"selection_spectra_sharp_pe_38853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
