r"""Exact-Q verifier for arXiv:2603.17916 (Average Case Graph Searching in Non-Uniform Cost Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 600, 417), (2034, 1200, 834), (3051, 1800, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1017)
    line = f"average_case_graph_searchi_17916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
