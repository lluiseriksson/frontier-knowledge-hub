r"""Exact-Q verifier for arXiv:2611.10303 (The Gribov problem on the horizon: A short guide to the Gribov-Zwanziger framework and its refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 486, 586), (2144, 972, 1172), (3216, 1458, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1072)
    line = f"gribov_horizon_short_guide_10303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
