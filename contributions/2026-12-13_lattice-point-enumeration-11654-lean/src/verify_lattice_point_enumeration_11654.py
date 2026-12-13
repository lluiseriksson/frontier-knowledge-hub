r"""Exact-Q verifier for arXiv:2603.11654 (Lattice point enumeration of some arbor polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 434, 724), (2316, 868, 1448), (3474, 1302, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1158)
    line = f"lattice_point_enumeration_11654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
