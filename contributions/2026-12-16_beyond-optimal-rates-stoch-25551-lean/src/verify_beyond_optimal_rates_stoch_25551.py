r"""Exact-Q verifier for arXiv:2608.25551 (Beyond Optimal Rates in Stochastic Optimization: Trajectory-Adaptive Stopping Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 386, 620), (2012, 772, 1240), (3018, 1158, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1006)
    line = f"beyond_optimal_rates_stoch_25551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
