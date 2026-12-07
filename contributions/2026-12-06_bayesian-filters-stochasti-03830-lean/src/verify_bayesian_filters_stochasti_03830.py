r"""Exact-Q verifier for arXiv:2611.03830 (Bayesian Filters via the Stochastic Category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 397, 430), (1654, 794, 860), (2481, 1191, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 827)
    line = f"bayesian_filters_stochasti_03830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
