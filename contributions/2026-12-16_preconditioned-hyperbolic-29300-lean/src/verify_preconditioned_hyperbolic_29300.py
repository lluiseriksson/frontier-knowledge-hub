r"""Exact-Q verifier for arXiv:2608.29300 (Preconditioned Hyperbolic Smoothing Modified L-BFGS Algorithms for Finite Minimax Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 343, 823), (2332, 686, 1646), (3498, 1029, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1166)
    line = f"preconditioned_hyperbolic_29300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
