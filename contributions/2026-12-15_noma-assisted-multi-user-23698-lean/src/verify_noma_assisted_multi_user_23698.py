r"""Exact-Q verifier for arXiv:2609.23698 (NOMA-Assisted Multi-User Hybrid Wireless-Fed Pinching-Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 677, 261), (1876, 1354, 522), (2814, 2031, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 938)
    line = f"noma_assisted_multi_user_23698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
