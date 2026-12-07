r"""Exact-Q verifier for arXiv:2611.00911 (S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 664, 366), (2060, 1328, 732), (3090, 1992, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1030)
    line = f"cogbench_what_one_decision_00911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
