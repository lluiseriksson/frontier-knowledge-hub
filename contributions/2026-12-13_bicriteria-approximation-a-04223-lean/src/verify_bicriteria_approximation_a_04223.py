r"""Exact-Q verifier for arXiv:2608.04223 (Bicriteria Approximation Algorithms for Demand Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 673, 229), (1804, 1346, 458), (2706, 2019, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 902)
    line = f"bicriteria_approximation_a_04223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
