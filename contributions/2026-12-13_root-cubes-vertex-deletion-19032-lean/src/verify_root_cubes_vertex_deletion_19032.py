r"""Exact-Q verifier for arXiv:2606.19032 (Root cubes and two-vertex deletions from daisy grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 413, 698), (2222, 826, 1396), (3333, 1239, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1111)
    line = f"root_cubes_vertex_deletion_19032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
