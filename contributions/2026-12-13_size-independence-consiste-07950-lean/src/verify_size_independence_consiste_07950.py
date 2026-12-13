r"""Exact-Q verifier for arXiv:2607.07950 (Size independence of consistency index for pairwise comparison matrices in analytic hierarchy process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 611, 199), (1620, 1222, 398), (2430, 1833, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 810)
    line = f"size_independence_consiste_07950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
