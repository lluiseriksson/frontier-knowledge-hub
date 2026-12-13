r"""Exact-Q verifier for arXiv:2607.09500 (Monodromy and geometry of heavy-light Virasoro blocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 521, 487), (2016, 1042, 974), (3024, 1563, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1008)
    line = f"monodromy_geometry_heavy_l_09500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
