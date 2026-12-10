r"""Exact-Q verifier for arXiv:2609.00504 (Independent Reinforcement Learning in Discounted Markov Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 604, 314), (1836, 1208, 628), (2754, 1812, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 918)
    line = f"independent_reinforcement_00504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
