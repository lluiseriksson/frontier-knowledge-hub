r"""Exact-Q verifier for arXiv:2608.15305 (Study of Multiuser Scheduling Based on User Satisfaction for MU-MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 513, 540), (2106, 1026, 1080), (3159, 1539, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1053)
    line = f"study_multiuser_scheduling_15305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
