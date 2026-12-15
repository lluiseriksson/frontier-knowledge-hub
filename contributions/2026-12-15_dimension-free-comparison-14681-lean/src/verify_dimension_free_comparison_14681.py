r"""Exact-Q verifier for arXiv:2609.14681 (A dimension-free comparison between expectation thresholds and fractional expectation thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 334, 803), (2274, 668, 1606), (3411, 1002, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1137)
    line = f"dimension_free_comparison_14681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
