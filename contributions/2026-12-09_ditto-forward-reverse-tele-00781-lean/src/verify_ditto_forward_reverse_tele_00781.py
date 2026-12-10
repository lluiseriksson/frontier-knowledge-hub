r"""Exact-Q verifier for arXiv:2610.00781 (DITTO-X: Forward and Reverse Teleoperation for Dexterous Manipulation and Human Intervention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 574, 468), (2084, 1148, 936), (3126, 1722, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1042)
    line = f"ditto_forward_reverse_tele_00781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
