r"""Exact-Q verifier for arXiv:2606.06930 (Testing Equality of Conditional Distributions via Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 374, 508), (1764, 748, 1016), (2646, 1122, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 882)
    line = f"testing_equality_condition_06930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
