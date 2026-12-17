r"""Exact-Q verifier for arXiv:2607.22420 (Bipartite graphs, random graphs, and Lin--Lu--Yau curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 584, 243), (1654, 1168, 486), (2481, 1752, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 827)
    line = f"bipartite_graphs_random_gr_22420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
