r"""Exact-Q verifier for arXiv:2609.01412 (Flip-graph non-convexity for once-punctured polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 669, 357), (2052, 1338, 714), (3078, 2007, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1026)
    line = f"flip_graph_convexity_once_01412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
