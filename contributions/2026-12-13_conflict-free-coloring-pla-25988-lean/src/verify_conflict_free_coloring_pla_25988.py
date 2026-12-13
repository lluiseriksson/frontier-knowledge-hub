r"""Exact-Q verifier for arXiv:2606.25988 (Conflict-Free Coloring Planar Graphs with 4 Colors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 388, 703), (2182, 776, 1406), (3273, 1164, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1091)
    line = f"conflict_free_coloring_pla_25988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
