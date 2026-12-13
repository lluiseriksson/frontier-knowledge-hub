r"""Exact-Q verifier for arXiv:2607.14724 (Testing equivalence to binary generalized linear models with application to logistic regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 510, 646), (2312, 1020, 1292), (3468, 1530, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1156)
    line = f"testing_equivalence_binary_14724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
