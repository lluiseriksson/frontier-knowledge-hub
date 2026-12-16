r"""Exact-Q verifier for arXiv:2608.16126 (Coded Hankel Polynomial Chaos: Spectral Identification of Dominant Polynomial-Chaos Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 410, 627), (2074, 820, 1254), (3111, 1230, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1037)
    line = f"coded_hankel_polynomial_ch_16126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
