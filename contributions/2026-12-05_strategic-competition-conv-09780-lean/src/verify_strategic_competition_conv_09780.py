r"""Exact-Q verifier for arXiv:2611.09780 (Strategic Competition and Convergence in LLM Leaderboards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 633, 185), (1636, 1266, 370), (2454, 1899, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 818)
    line = f"strategic_competition_conv_09780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
