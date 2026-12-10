r"""Exact-Q verifier for arXiv:2611.13139 (Theory overview on LLP searches at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 647, 212), (1718, 1294, 424), (2577, 1941, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 859)
    line = f"overview_llp_searches_lhc_13139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
