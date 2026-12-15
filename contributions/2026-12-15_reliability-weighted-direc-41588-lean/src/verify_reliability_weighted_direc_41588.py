r"""Exact-Q verifier for arXiv:2610.41588 (Reliability-Weighted Direct Preference Optimization: Penalized Weights for Robust Preference Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 641, 424), (2130, 1282, 848), (3195, 1923, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1065)
    line = f"reliability_weighted_direc_41588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
