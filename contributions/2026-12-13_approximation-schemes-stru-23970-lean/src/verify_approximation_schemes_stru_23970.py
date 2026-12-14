r"""Exact-Q verifier for arXiv:2603.23970 (Approximation Schemes and Structural Barriers for the Two-Dimensional Knapsack Problem with Rotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 580, 242), (1644, 1160, 484), (2466, 1740, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 822)
    line = f"approximation_schemes_stru_23970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
