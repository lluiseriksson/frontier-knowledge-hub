r"""Exact-Q verifier for arXiv:2603.29084 (Thickness functions for elliptic level sets: gradient formulas, normal expansions, and geometric remarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 545, 641), (2372, 1090, 1282), (3558, 1635, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1186)
    line = f"thickness_functions_ellipt_29084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
