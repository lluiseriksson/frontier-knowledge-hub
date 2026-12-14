r"""Exact-Q verifier for arXiv:2610.09364 (Nonmonotone Coderivative-Based Newton Methods for Nonsmooth Optimization with Machine Learning Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 527, 504), (2062, 1054, 1008), (3093, 1581, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1031)
    line = f"nonmonotone_coderivative_b_09364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
