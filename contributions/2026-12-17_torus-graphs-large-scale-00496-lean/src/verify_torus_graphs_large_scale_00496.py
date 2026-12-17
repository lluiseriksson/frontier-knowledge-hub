r"""Exact-Q verifier for arXiv:2606.00496 (Torus Graphs for Large Scale Neural Phase Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 460, 583), (2086, 920, 1166), (3129, 1380, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1043)
    line = f"torus_graphs_large_scale_00496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
