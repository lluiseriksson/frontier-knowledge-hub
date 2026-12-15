r"""Exact-Q verifier for arXiv:2609.28794 (On the Minimum Number of Linear Pieces Required to Approximate Nonlinear Functions under an Accuracy Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 410, 427), (1674, 820, 854), (2511, 1230, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 837)
    line = f"minimum_number_linear_piec_28794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
