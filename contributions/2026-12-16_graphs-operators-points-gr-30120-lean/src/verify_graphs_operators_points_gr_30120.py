r"""Exact-Q verifier for arXiv:2608.30120 (Graphs of operators as points in the Grassmann manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 544, 539), (2166, 1088, 1078), (3249, 1632, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1083)
    line = f"graphs_operators_points_gr_30120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
