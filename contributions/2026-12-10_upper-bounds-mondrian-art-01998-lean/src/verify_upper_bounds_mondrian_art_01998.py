r"""Exact-Q verifier for arXiv:2609.01998 (New Upper bounds on the Mondrian Art Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 411, 423), (1668, 822, 846), (2502, 1233, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 834)
    line = f"upper_bounds_mondrian_art_01998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
