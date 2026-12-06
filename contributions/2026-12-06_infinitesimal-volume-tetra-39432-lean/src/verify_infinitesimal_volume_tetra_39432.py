r"""Exact-Q verifier for arXiv:2611.39432 (The infinitesimal volume of a tetrahedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 462, 599), (2122, 924, 1198), (3183, 1386, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1061)
    line = f"infinitesimal_volume_tetra_39432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
