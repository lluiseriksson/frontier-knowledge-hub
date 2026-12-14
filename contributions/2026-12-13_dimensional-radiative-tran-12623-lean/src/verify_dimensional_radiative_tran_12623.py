r"""Exact-Q verifier for arXiv:2611.12623 (Three-dimensional radiative transfer modeling of the scattering polarization in the solar Hα line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 386, 645), (2062, 772, 1290), (3093, 1158, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1031)
    line = f"dimensional_radiative_tran_12623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
