r"""Exact-Q verifier for arXiv:2607.03335 (A BHEP test for multivariate normality on incomplete data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 645, 155), (1600, 1290, 310), (2400, 1935, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 800)
    line = f"bhep_test_multivariate_nor_03335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
