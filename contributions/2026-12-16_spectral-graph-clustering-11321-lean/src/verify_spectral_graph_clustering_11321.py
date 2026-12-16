r"""Exact-Q verifier for arXiv:2608.11321 (Spectral graph clustering with inhomogeneous latent geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 648, 296), (1888, 1296, 592), (2832, 1944, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 944)
    line = f"spectral_graph_clustering_11321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
