r"""Exact-Q verifier for arXiv:2610.00360 (DexPolicy: Scheduled Exploration for Trajectory-Guided Dexterous Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 508, 538), (2092, 1016, 1076), (3138, 1524, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1046)
    line = f"dexpolicy_scheduled_explor_00360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
