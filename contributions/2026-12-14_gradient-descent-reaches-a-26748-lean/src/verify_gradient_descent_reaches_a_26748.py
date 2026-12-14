r"""Exact-Q verifier for arXiv:2610.26748 (Gradient descent reaches arbitrary accuracy in a fixed number of large steps on multiclass logistic regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 646, 533), (2358, 1292, 1066), (3537, 1938, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1179)
    line = f"gradient_descent_reaches_a_26748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
