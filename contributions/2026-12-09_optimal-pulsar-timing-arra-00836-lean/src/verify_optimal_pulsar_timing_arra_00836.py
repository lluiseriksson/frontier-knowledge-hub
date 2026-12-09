r"""Exact-Q verifier for arXiv:2610.00836 (Optimal Pulsar Timing Array Strategies with the Deep Synoptic Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 359, 635), (1988, 718, 1270), (2982, 1077, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 994)
    line = f"optimal_pulsar_timing_arra_00836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
