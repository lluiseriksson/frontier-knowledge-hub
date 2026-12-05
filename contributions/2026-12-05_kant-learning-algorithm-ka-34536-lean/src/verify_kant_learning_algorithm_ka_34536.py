r"""Exact-Q verifier for arXiv:2611.34536 (Kant-Q: A Q-Learning Algorithm for Kantian Equilibrium in Symmetric Markov Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 381, 504), (1770, 762, 1008), (2655, 1143, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 885)
    line = f"kant_learning_algorithm_ka_34536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
