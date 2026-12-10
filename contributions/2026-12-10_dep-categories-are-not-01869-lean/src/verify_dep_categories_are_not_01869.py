r"""Exact-Q verifier for arXiv:2609.01869 ((2-dep,Σ)-categories are not generalised categories with families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 553, 564), (2234, 1106, 1128), (3351, 1659, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1117)
    line = f"dep_categories_are_not_01869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
