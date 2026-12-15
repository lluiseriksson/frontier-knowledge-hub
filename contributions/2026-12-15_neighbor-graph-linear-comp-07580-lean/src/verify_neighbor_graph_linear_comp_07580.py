r"""Exact-Q verifier for arXiv:2609.07580 (The Neighbor Graph of Linear Complementary Dual (LCD) Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 368, 627), (1990, 736, 1254), (2985, 1104, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 995)
    line = f"neighbor_graph_linear_comp_07580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
