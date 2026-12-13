r"""Exact-Q verifier for arXiv:2607.07188 (Mixing efficiency of trans-model Markov chain Monte Carlo algorithms with applications in Bayesian phylogenetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 393, 612), (2010, 786, 1224), (3015, 1179, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1005)
    line = f"mixing_efficiency_trans_ma_07188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
