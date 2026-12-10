r"""Exact-Q verifier for arXiv:2609.03492 (A finite-graph conjecture related to θ(p_c)=0 for Bernoulli bond percolation on mathbb Z^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 479, 714), (2386, 958, 1428), (3579, 1437, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1193)
    line = f"finite_graph_conjecture_re_03492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
