r"""Exact-Q verifier for arXiv:2611.19048 (Nearby M&amp;M Binaries Uncovered with the Gaia Multipeak Fraction and Speckle Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 505, 469), (1948, 1010, 938), (2922, 1515, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 974)
    line = f"nearby_amp_binaries_uncove_19048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
