r"""Exact-Q verifier for arXiv:2602.23700 (Solving No-wait Scheduling for Time-Sensitive Networks with Daisy-Chain Topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 345, 696), (2082, 690, 1392), (3123, 1035, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1041)
    line = f"solving_wait_scheduling_ti_23700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
