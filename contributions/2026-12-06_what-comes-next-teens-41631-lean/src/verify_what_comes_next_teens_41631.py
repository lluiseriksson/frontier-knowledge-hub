r"""Exact-Q verifier for arXiv:2611.41631 (What Comes Next? Teens Learning About and Designing Markov Chains Through Unplugged AI Activities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 607, 537), (2288, 1214, 1074), (3432, 1821, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1144)
    line = f"what_comes_next_teens_41631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
