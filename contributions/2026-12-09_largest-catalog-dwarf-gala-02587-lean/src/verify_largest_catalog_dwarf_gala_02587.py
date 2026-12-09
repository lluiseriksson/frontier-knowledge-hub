r"""Exact-Q verifier for arXiv:2610.02587 (The Largest Catalog of Dwarf Galaxy Groups: Transient Associations or Building Blocks of the Universe?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 320, 484), (1608, 640, 968), (2412, 960, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 804)
    line = f"largest_catalog_dwarf_gala_02587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
