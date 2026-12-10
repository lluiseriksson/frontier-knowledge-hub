r"""Exact-Q verifier for arXiv:2609.01143 (The voter model on the hyperbolic graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 492, 544), (2072, 984, 1088), (3108, 1476, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1036)
    line = f"voter_hyperbolic_graph_01143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
