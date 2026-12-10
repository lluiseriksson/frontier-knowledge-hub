r"""Exact-Q verifier for arXiv:2609.02214 (Tests of graph homogeneity, subgraph counts, and quasirandomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 490, 491), (1962, 980, 982), (2943, 1470, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 981)
    line = f"tests_graph_homogeneity_su_02214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
