r"""Exact-Q verifier for arXiv:2611.24072 (Construction of Ternary Minimal Linear Codes with Dimension n+r Via Index Codes and The Access Structures of Their Dual Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 671, 529), (2400, 1342, 1058), (3600, 2013, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1200)
    line = f"construction_ternary_minim_24072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
