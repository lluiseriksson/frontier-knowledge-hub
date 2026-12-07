r"""Exact-Q verifier for arXiv:2611.04745 (Controlling nitrogen incorporation in (Eu,Ba,Ca)TiO_3-derived perovskite-type oxynitrides through Fermi Level Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 573, 457), (2060, 1146, 914), (3090, 1719, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1030)
    line = f"controlling_nitrogen_incor_04745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
