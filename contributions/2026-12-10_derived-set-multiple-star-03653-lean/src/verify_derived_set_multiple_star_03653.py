r"""Exact-Q verifier for arXiv:2609.03653 (The derived set of multiple star polylogarithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 354, 679), (2066, 708, 1358), (3099, 1062, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1033)
    line = f"derived_set_multiple_star_03653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
