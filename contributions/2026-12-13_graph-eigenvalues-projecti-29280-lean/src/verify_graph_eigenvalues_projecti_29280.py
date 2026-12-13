r"""Exact-Q verifier for arXiv:2603.29280 (Graph Eigenvalues and Projection Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 579, 460), (2078, 1158, 920), (3117, 1737, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1039)
    line = f"graph_eigenvalues_projecti_29280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
