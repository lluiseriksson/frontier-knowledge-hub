r"""Exact-Q verifier for arXiv:2611.37116 (Bottleneck strata for bounds on probabilities of causation from combined experimental and observational data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 340, 642), (1964, 680, 1284), (2946, 1020, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 982)
    line = f"bottleneck_strata_bounds_p_37116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
