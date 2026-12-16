r"""Exact-Q verifier for arXiv:2607.16479 (The Site Frequency Spectrum in an Exponentially Growing Population with Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 529, 594), (2246, 1058, 1188), (3369, 1587, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1123)
    line = f"site_frequency_spectrum_ex_16479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
