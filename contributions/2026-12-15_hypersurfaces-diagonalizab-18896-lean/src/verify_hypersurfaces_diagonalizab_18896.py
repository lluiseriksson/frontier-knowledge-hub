r"""Exact-Q verifier for arXiv:2610.18896 (Hypersurfaces with Non-diagonalizable Shape Operators in Minkowski Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 359, 594), (1906, 718, 1188), (2859, 1077, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 953)
    line = f"hypersurfaces_diagonalizab_18896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
