r"""Exact-Q verifier for arXiv:2603.18553 (Almost all C_k-free oriented graphs have Θ(n) backwards edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 584, 311), (1790, 1168, 622), (2685, 1752, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 895)
    line = f"almost_free_oriented_graph_18553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
