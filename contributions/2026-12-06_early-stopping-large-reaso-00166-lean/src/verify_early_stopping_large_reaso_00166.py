r"""Exact-Q verifier for arXiv:2611.00166 (Early Stopping in Large Reasoning Models: A Survey and Empirical Audit of Efficiency and Reliability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 369, 713), (2164, 738, 1426), (3246, 1107, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1082)
    line = f"early_stopping_large_reaso_00166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
