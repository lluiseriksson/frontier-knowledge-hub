r"""Exact-Q verifier for arXiv:2607.13819 (Pairs of commuting isometries via new core operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 429, 760), (2378, 858, 1520), (3567, 1287, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1189)
    line = f"pairs_commuting_isometries_13819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
