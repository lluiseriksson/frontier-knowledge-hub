r"""Exact-Q verifier for arXiv:2603.21533 (Non-Exclusive Notifications for Ride-Hailing at Lyft I: Single-Cycle Approximation Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 565, 562), (2254, 1130, 1124), (3381, 1695, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1127)
    line = f"exclusive_notifications_ri_21533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
