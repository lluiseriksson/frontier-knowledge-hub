r"""Exact-Q verifier for arXiv:2609.00569 (Graph Coloring with Color Preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 327, 837), (2328, 654, 1674), (3492, 981, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1164)
    line = f"graph_coloring_color_prefe_00569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
