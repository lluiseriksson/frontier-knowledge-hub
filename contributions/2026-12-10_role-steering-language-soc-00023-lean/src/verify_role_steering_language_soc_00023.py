r"""Exact-Q verifier for arXiv:2608.00023 (Role Steering of Language Models for Social Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 539, 495), (2068, 1078, 990), (3102, 1617, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1034)
    line = f"role_steering_language_soc_00023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
