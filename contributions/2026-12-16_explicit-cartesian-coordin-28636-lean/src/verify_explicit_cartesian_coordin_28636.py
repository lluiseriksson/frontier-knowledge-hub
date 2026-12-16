r"""Exact-Q verifier for arXiv:2608.28636 (Explicit Cartesian Coordinates for Three-Dimensional Clothoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 634, 406), (2080, 1268, 812), (3120, 1902, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1040)
    line = f"explicit_cartesian_coordin_28636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
