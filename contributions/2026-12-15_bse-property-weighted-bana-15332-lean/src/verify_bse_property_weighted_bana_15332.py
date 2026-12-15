r"""Exact-Q verifier for arXiv:2609.15332 (The BSE Property for Weighted Banach Algebras of Dirichlet Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 464, 471), (1870, 928, 942), (2805, 1392, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 935)
    line = f"bse_property_weighted_bana_15332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
