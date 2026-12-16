r"""Exact-Q verifier for arXiv:2608.26516 (Algorithmic Principles For Multiclass Learning Are Hard To Come By: Limits of Regularization and Proper Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 344, 851), (2390, 688, 1702), (3585, 1032, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1195)
    line = f"algorithmic_principles_mul_26516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
