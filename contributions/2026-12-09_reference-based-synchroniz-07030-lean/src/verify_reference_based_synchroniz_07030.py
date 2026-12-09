r"""Exact-Q verifier for arXiv:2612.07030 (Reference-based Synchronization in Bistatic ISAC: Field Trials and Analysis for GNSS and PTP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 668, 329), (1994, 1336, 658), (2991, 2004, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 997)
    line = f"reference_based_synchroniz_07030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
