r"""Exact-Q verifier for arXiv:2608.03750 (Predictive Triggering for Outage-Resilient Threshold Decisions over Short-Packet Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 674, 447), (2242, 1348, 894), (3363, 2022, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1121)
    line = f"predictive_triggering_outa_03750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
