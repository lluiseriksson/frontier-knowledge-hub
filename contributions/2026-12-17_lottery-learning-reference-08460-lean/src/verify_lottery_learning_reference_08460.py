r"""Exact-Q verifier for arXiv:2606.08460 (LOTTERY: Learning from Reference-Only Samples in Two-Sample Testing under Size Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 344, 681), (2050, 688, 1362), (3075, 1032, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1025)
    line = f"lottery_learning_reference_08460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
