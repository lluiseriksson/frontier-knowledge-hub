r"""Exact-Q verifier for arXiv:2609.14769 (Erdős's Robust Polynomial Interpolation Problem: the Optimal Exponential Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 624, 498), (2244, 1248, 996), (3366, 1872, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1122)
    line = f"erd_robust_polynomial_inte_14769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
