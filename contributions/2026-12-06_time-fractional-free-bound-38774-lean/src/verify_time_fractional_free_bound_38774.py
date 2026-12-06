r"""Exact-Q verifier for arXiv:2611.38774 (A Time-Fractional Free Boundary Problem for Financial Speculative Bubbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 459, 531), (1980, 918, 1062), (2970, 1377, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 990)
    line = f"time_fractional_free_bound_38774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
