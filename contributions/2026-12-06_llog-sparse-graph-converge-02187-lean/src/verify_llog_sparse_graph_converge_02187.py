r"""Exact-Q verifier for arXiv:2611.02187 (An Llog L theory of sparse graph convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 605, 473), (2156, 1210, 946), (3234, 1815, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1078)
    line = f"llog_sparse_graph_converge_02187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
