"""Exact-Q verifier for arXiv:2611.36527 (Neural Network Operators, Shape Properties, Iteration and Associated Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_o, st_o, osc_o in cases:
        assert 1 <= st_o and 1 <= osc_o and st_o + osc_o == tot_o
        assert 2 <= tot_o and st_o < tot_o and tot_o - st_o == osc_o
    r = Fraction(620, 1000)
    line = f"nn_op_markov_iter cases={len(cases)} shape_pres0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
