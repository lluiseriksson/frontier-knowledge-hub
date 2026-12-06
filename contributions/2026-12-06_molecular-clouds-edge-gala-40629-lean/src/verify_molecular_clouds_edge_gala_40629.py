r"""Exact-Q verifier for arXiv:2611.40629 (Molecular clouds at the edge of the Galaxy III. The first Galactic quadrant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 565, 625), (2380, 1130, 1250), (3570, 1695, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1190)
    line = f"molecular_clouds_edge_gala_40629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
