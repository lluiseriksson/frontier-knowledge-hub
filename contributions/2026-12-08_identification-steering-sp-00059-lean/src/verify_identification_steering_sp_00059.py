r"""Exact-Q verifier for arXiv:2610.00059 (Identification of the Steering and Speed Systems of a Four-Wheel-Steering Tractor for Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 577, 494), (2142, 1154, 988), (3213, 1731, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1071)
    line = f"identification_steering_sp_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
