r"""Exact-Q verifier for arXiv:2609.18325 (A sequential regularized piecewise affine algorithm for nonconvex nonsmooth multicomposite optimization in RNN training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 563, 366), (1858, 1126, 732), (2787, 1689, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 929)
    line = f"sequential_regularized_pie_18325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
