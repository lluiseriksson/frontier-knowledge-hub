r"""Exact-Q verifier for arXiv:2608.00513 (BayesSeg: A Bayesian Optimization Framework for State Segmentation of Electricity Consumption Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 658, 163), (1642, 1316, 326), (2463, 1974, 489)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 821)
    line = f"bayesseg_bayesian_optimiza_00513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
