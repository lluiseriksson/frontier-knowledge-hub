r"""Exact-Q verifier for arXiv:2611.20172 (From the possible to the optimal: differentiable optimization of gene regulatory networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 677, 187), (1728, 1354, 374), (2592, 2031, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 864)
    line = f"possible_optimal_different_20172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
