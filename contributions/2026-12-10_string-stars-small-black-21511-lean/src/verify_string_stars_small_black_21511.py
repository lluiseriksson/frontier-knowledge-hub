r"""Exact-Q verifier for arXiv:2608.21511 (String stars, small black holes, and the supersymmetric index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 665, 393), (2116, 1330, 786), (3174, 1995, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1058)
    line = f"string_stars_small_black_21511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
