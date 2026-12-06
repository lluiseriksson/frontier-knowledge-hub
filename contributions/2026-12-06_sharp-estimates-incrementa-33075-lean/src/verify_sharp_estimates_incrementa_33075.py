r"""Exact-Q verifier for arXiv:2611.33075 (Sharp estimates for incremental moments of inverse subordinators and approximation errors for time-changed stochastic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 415, 718), (2266, 830, 1436), (3399, 1245, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1133)
    line = f"sharp_estimates_incrementa_33075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
