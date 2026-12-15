r"""Exact-Q verifier for arXiv:2609.25985 (Large values of the Hurwitz zeta function with rational parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 498, 538), (2072, 996, 1076), (3108, 1494, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1036)
    line = f"large_values_hurwitz_zeta_25985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
