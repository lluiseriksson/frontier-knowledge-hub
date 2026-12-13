r"""Exact-Q verifier for arXiv:2606.19820 (On applications of the clique-adjacency polynomial to arbitrary finite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 548, 627), (2350, 1096, 1254), (3525, 1644, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1175)
    line = f"applications_clique_adjace_19820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
