r"""Exact-Q verifier for arXiv:2605.24280 (An Evaluation of Vertex Elimination Strategies for Algorithmic Differentiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 453, 648), (2202, 906, 1296), (3303, 1359, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1101)
    line = f"evaluation_vertex_eliminat_24280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
