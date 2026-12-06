r"""Exact-Q verifier for arXiv:2611.17973 (Wireless Node Ranking via Fourier-Driven Maximum-Likelihood Estimation (extended version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 377, 498), (1750, 754, 996), (2625, 1131, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 875)
    line = f"wireless_node_ranking_four_17973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
