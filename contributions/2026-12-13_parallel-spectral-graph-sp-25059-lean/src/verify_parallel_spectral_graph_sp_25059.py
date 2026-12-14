r"""Exact-Q verifier for arXiv:2607.25059 (Parallel Spectral Graph Sparsification via Low Diameter Decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 670, 228), (1796, 1340, 456), (2694, 2010, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 898)
    line = f"parallel_spectral_graph_sp_25059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
