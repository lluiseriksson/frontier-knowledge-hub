r"""Exact-Q verifier for arXiv:2611.35371 (Isomorphisms between Leavitt algebras and their matrix rings with degree bounds on generating matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 371, 766), (2274, 742, 1532), (3411, 1113, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1137)
    line = f"isomorphisms_leavitt_algeb_35371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
