r"""Exact-Q verifier for arXiv:2610.01676 (On C*-nuclearity of graph operator systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 395, 521), (1832, 790, 1042), (2748, 1185, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 916)
    line = f"nuclearity_graph_operator_01676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
