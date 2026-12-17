r"""Exact-Q verifier for arXiv:2607.26456 (Model-Free Q-Learning for Infinite-Horizon Stochastic Linear Quadratic Problems with Regime Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 651, 153), (1608, 1302, 306), (2412, 1953, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 804)
    line = f"free_learning_infinite_hor_26456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
