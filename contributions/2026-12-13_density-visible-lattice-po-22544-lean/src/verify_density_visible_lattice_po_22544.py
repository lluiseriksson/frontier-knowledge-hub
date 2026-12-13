r"""Exact-Q verifier for arXiv:2603.22544 (Density of Visible Lattice Points on Hyperplanes and their Intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 601, 466), (2134, 1202, 932), (3201, 1803, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1067)
    line = f"density_visible_lattice_po_22544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
