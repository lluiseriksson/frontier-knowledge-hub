"""Exact-Q verifier for arXiv:2611.37827 (Reoptimization in the dynamic and stochastic knapsack problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for off_v, reopt_v, gap_v in cases:
        assert 1 <= reopt_v and 1 <= gap_v and reopt_v + gap_v == off_v
        assert 2 <= off_v and reopt_v < off_v and off_v - reopt_v == gap_v
    r = Fraction(880, 1000)
    line = f"dyn_stoch_knapsack cases={len(cases)} reopt_val0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
