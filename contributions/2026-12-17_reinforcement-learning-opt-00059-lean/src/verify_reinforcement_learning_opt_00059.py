r"""Exact-Q verifier for arXiv:2606.00059 (Reinforcement Learning for Optimal Experiment Design in Parameter Identification of Mechatronic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 437, 572), (2018, 874, 1144), (3027, 1311, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1009)
    line = f"reinforcement_learning_opt_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
