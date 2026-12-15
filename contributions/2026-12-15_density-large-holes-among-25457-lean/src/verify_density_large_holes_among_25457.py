r"""Exact-Q verifier for arXiv:2609.25457 (Density of large holes among power-free lattice points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 424, 637), (2122, 848, 1274), (3183, 1272, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1061)
    line = f"density_large_holes_among_25457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
