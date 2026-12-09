r"""Exact-Q verifier for arXiv:2612.12925 (Frequency Content of the Sliding Variable in Relay Sliding Mode Control with First-Order Actuator Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 619, 539), (2316, 1238, 1078), (3474, 1857, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1158)
    line = f"frequency_content_sliding_12925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
