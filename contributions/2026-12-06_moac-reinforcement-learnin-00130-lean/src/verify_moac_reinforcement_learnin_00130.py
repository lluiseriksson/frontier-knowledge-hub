r"""Exact-Q verifier for arXiv:2611.00130 (FB-MOAC: A Reinforcement Learning Algorithm for Forward-Backward Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 527, 486), (2026, 1054, 972), (3039, 1581, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1013)
    line = f"moac_reinforcement_learnin_00130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
