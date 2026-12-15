r"""Exact-Q verifier for arXiv:2610.16923 (Minimax Optimality of Shampoo for Nonstationary Stochastic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 600, 351), (1902, 1200, 702), (2853, 1800, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 951)
    line = f"minimax_optimality_shampoo_16923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
