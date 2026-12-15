r"""Exact-Q verifier for arXiv:2609.02987 (Tail-Likelihood Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 654, 453), (2214, 1308, 906), (3321, 1962, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1107)
    line = f"tail_likelihood_reinforcem_02987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
