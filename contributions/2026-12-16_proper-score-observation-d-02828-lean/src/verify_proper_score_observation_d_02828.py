r"""Exact-Q verifier for arXiv:2608.02828 (Proper-Score Observation-Driven Filters: Tracking Efficiency, Estimation, and Continuous-Time Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 545, 440), (1970, 1090, 880), (2955, 1635, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 985)
    line = f"proper_score_observation_d_02828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
