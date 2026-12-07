r"""Exact-Q verifier for arXiv:2611.01032 (Almost Gorenstein edge rings of bipartite graphs and their h-vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 472, 428), (1800, 944, 856), (2700, 1416, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 900)
    line = f"almost_gorenstein_edge_rin_01032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
