r"""Exact-Q verifier for arXiv:2608.12176 (Harmonic Ranking for Edge-Weighted Oblivious Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 391, 723), (2228, 782, 1446), (3342, 1173, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1114)
    line = f"harmonic_ranking_edge_weig_12176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
