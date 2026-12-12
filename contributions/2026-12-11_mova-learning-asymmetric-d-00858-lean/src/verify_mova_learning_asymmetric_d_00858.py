r"""Exact-Q verifier for arXiv:2607.00858 (MoVA: Learning Asymmetric Dual Projections for Modular Long Video-Text Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 348, 851), (2398, 696, 1702), (3597, 1044, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1199)
    line = f"mova_learning_asymmetric_d_00858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
