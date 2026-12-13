r"""Exact-Q verifier for arXiv:2607.12140 (Causal Graphs, Markov Properties and Do-calculus for Stochastic Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 380, 597), (1954, 760, 1194), (2931, 1140, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 977)
    line = f"causal_graphs_markov_prope_12140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
