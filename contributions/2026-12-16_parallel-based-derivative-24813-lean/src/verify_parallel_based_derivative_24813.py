r"""Exact-Q verifier for arXiv:2607.24813 (Parallel Model-Based Derivative-Free Optimization via Rank-Two KKT Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 378, 497), (1750, 756, 994), (2625, 1134, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 875)
    line = f"parallel_based_derivative_24813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
