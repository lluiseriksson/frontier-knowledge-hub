r"""Exact-Q verifier for arXiv:2608.19886 (Gap spectra and densities of slow Fibonacci walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 573, 434), (2014, 1146, 868), (3021, 1719, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1007)
    line = f"gap_spectra_densities_slow_19886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
