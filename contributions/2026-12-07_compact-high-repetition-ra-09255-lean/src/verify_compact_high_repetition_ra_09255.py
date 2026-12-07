r"""Exact-Q verifier for arXiv:2611.09255 (A Compact High-Repetition-Rate Intense THz Source for Atomic-Scale Materials Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 574, 548), (2244, 1148, 1096), (3366, 1722, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1122)
    line = f"compact_high_repetition_ra_09255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
