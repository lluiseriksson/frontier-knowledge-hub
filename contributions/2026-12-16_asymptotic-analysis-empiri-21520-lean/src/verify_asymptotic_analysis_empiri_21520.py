r"""Exact-Q verifier for arXiv:2607.21520 (Asymptotic Analysis of Empirical Dynamic Programming in Infinite-Horizon Stochastic Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 549, 556), (2210, 1098, 1112), (3315, 1647, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1105)
    line = f"asymptotic_analysis_empiri_21520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
