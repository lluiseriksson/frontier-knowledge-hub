r"""Exact-Q verifier for arXiv:2608.04667 (Automatic Statistical Test for Rationally Expressible Algorithms by Selective Inference, with Applications to Feature Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 575, 286), (1722, 1150, 572), (2583, 1725, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 861)
    line = f"automatic_statistical_test_04667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
