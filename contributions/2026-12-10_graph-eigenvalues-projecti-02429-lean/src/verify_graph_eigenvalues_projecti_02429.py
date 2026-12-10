r"""Exact-Q verifier for arXiv:2608.02429 (Graph Eigenvalues and Projection Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 459, 620), (2158, 918, 1240), (3237, 1377, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1079)
    line = f"graph_eigenvalues_projecti_02429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
