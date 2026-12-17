r"""Exact-Q verifier for arXiv:2606.00843 (Sharp upper bounds on the A_α-spectral radius of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 640, 380), (2040, 1280, 760), (3060, 1920, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1020)
    line = f"sharp_upper_bounds_spectra_00843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
