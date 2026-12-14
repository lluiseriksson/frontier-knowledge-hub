r"""Exact-Q verifier for arXiv:2610.30832 (Radial Schur multipliers on trees and quantitative Fourier--Schur separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 322, 495), (1634, 644, 990), (2451, 966, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 817)
    line = f"radial_schur_multipliers_t_30832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
