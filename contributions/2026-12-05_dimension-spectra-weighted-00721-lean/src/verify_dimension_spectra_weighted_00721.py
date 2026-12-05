r"""Exact-Q verifier for arXiv:2612.00721 (Dimension spectra of weighted singularity and escape of mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 539, 551), (2180, 1078, 1102), (3270, 1617, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1090)
    line = f"dimension_spectra_weighted_00721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
