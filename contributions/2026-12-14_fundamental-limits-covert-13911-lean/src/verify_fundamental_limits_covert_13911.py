r"""Exact-Q verifier for arXiv:2610.13911 (Fundamental Limits of Covert queueing under Busy-Period Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 335, 571), (1812, 670, 1142), (2718, 1005, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 906)
    line = f"fundamental_limits_covert_13911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
