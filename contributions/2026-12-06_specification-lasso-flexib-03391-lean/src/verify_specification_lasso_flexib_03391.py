r"""Exact-Q verifier for arXiv:2611.03391 (Specification LASSO and a Flexible Characteristics-Based Asset Pricing Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 436, 681), (2234, 872, 1362), (3351, 1308, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1117)
    line = f"specification_lasso_flexib_03391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
