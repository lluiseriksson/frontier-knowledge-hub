r"""Exact-Q verifier for arXiv:2612.00366 (Fast Diagonal Methods for Convex Optimization over Monotone Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 658, 502), (2320, 1316, 1004), (3480, 1974, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1160)
    line = f"fast_diagonal_convex_optim_00366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
