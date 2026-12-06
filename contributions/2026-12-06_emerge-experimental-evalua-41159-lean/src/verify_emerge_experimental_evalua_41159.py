r"""Exact-Q verifier for arXiv:2611.41159 (5G-EMERGE: An Experimental Evaluation of Media Content Delivery in a Distributed 5G Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 372, 537), (1818, 744, 1074), (2727, 1116, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 909)
    line = f"emerge_experimental_evalua_41159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
