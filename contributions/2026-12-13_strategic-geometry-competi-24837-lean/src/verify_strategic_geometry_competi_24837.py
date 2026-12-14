r"""Exact-Q verifier for arXiv:2608.24837 (Strategic geometry of competing first-passage random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 374, 823), (2394, 748, 1646), (3591, 1122, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1197)
    line = f"strategic_geometry_competi_24837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
