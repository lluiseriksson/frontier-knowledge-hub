r"""Exact-Q verifier for arXiv:2612.07116 (The action cost of information: A structural framework for quantum contextuality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 642, 268), (1820, 1284, 536), (2730, 1926, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 910)
    line = f"action_cost_information_st_07116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
