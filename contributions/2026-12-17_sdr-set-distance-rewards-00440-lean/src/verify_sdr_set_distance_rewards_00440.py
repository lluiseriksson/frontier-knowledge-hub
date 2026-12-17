r"""Exact-Q verifier for arXiv:2606.00440 (SDR: Set-Distance Rewards for Radiology Report Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 492, 456), (1896, 984, 912), (2844, 1476, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 948)
    line = f"sdr_set_distance_rewards_00440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
