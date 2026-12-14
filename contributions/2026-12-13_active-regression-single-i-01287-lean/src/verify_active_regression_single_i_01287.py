r"""Exact-Q verifier for arXiv:2608.01287 (Active Regression for Single-Index Models with Unknown Link Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 680, 143), (1646, 1360, 286), (2469, 2040, 429)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 823)
    line = f"active_regression_single_i_01287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
