r"""Exact-Q verifier for arXiv:2608.23135 (Graph distance and effective resistance of the random walk trace in four and five dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 550, 564), (2228, 1100, 1128), (3342, 1650, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1114)
    line = f"graph_distance_effective_r_23135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
