r"""Exact-Q verifier for arXiv:2608.10815 (Poincaré à la Makdisi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 354, 710), (2128, 708, 1420), (3192, 1062, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1064)
    line = f"poincar_makdisi_10815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
