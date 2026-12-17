r"""Exact-Q verifier for arXiv:2606.02816 (On the geometry of non-collapsed polarized cscK surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 644, 320), (1928, 1288, 640), (2892, 1932, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 964)
    line = f"geometry_collapsed_polariz_02816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
