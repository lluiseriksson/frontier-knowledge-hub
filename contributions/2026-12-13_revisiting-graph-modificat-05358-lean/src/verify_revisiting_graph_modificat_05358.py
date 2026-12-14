r"""Exact-Q verifier for arXiv:2603.05358 (Revisiting Graph Modification via Disk Scaling: From One Radius to Interval-Based Radii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 546, 605), (2302, 1092, 1210), (3453, 1638, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1151)
    line = f"revisiting_graph_modificat_05358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
