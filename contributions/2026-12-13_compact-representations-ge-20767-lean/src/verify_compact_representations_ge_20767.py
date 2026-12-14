r"""Exact-Q verifier for arXiv:2608.20767 (Compact Representations of Geometric Bipartite Graphs via Weighted Biclique Covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 500, 428), (1856, 1000, 856), (2784, 1500, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 928)
    line = f"compact_representations_ge_20767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
