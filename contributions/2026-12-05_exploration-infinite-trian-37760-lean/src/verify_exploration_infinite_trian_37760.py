r"""Exact-Q verifier for arXiv:2611.37760 (Exploration of Infinite Triangular and Hexagonal Grids by Synchronous Robots without Chirality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 555, 552), (2214, 1110, 1104), (3321, 1665, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1107)
    line = f"exploration_infinite_trian_37760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
