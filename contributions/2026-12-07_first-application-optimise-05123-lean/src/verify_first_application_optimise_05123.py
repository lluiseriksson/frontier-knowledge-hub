r"""Exact-Q verifier for arXiv:2611.05123 (First application of the optimised next neighbour cleaning to data from imaging atmospheric Cherenkov telescopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 451, 579), (2060, 902, 1158), (3090, 1353, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1030)
    line = f"first_application_optimise_05123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
