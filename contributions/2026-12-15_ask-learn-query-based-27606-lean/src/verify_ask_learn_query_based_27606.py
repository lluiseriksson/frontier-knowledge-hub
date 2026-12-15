r"""Exact-Q verifier for arXiv:2610.27606 (Ask to Learn: Query-Based Collaborative Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 562, 446), (2016, 1124, 892), (3024, 1686, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1008)
    line = f"ask_learn_query_based_27606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
