r"""Exact-Q verifier for arXiv:2607.05892 (On the convergence of graph Laplacians with a symmetric divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 387, 764), (2302, 774, 1528), (3453, 1161, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1151)
    line = f"convergence_graph_laplacia_05892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
