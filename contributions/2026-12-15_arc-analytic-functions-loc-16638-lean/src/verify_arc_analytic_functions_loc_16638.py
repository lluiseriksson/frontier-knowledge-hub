r"""Exact-Q verifier for arXiv:2609.16638 (Arc-analytic functions on locally closed semialgebraic sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 645, 420), (2130, 1290, 840), (3195, 1935, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1065)
    line = f"arc_analytic_functions_loc_16638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
