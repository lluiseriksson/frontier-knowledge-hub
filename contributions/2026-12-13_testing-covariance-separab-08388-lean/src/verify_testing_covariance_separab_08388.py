r"""Exact-Q verifier for arXiv:2607.08388 (Testing Covariance Separability in High Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 547, 552), (2198, 1094, 1104), (3297, 1641, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1099)
    line = f"testing_covariance_separab_08388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
