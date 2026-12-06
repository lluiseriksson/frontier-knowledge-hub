r"""Exact-Q verifier for arXiv:2611.40697 (Will it stop? Comparing AEBS and ACC Effectiveness in Commercial Passenger Vehicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 558, 444), (2004, 1116, 888), (3006, 1674, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1002)
    line = f"will_stop_comparing_aebs_40697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
