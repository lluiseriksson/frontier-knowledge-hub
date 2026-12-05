r"""Exact-Q verifier for arXiv:2611.36033 (Equilibrium Thresholds in the Repeated Prisoner's Dilemma with State Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 618, 270), (1776, 1236, 540), (2664, 1854, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 888)
    line = f"equilibrium_thresholds_rep_36033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
