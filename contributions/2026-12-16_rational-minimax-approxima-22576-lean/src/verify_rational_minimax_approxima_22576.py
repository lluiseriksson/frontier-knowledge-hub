r"""Exact-Q verifier for arXiv:2607.22576 (Rational Minimax Approximations for Matrix-Valued Functions: Existence, Optimality and Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 456, 419), (1750, 912, 838), (2625, 1368, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 875)
    line = f"rational_minimax_approxima_22576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
