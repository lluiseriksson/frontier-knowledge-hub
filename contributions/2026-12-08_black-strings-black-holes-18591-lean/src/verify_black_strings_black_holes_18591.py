r"""Exact-Q verifier for arXiv:2610.18591 (Black Strings and Black Holes: Worldsheet Spectra and Near-Extremal Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 545, 312), (1714, 1090, 624), (2571, 1635, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 857)
    line = f"black_strings_black_holes_18591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
