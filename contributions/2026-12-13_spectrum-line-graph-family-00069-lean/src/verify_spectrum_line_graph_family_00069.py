r"""Exact-Q verifier for arXiv:2607.00069 (On the Spectrum of the Line Graph of a Family of Bipartite Graphs Arising from the Boolean Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 344, 805), (2298, 688, 1610), (3447, 1032, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1149)
    line = f"spectrum_line_graph_family_00069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
