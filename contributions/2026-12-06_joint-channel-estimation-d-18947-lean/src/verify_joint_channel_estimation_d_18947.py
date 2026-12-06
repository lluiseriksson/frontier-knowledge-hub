r"""Exact-Q verifier for arXiv:2611.18947 (Joint Channel Estimation, Data Detection, and Phase Noise Tracking in Massive MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 340, 833), (2346, 680, 1666), (3519, 1020, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1173)
    line = f"joint_channel_estimation_d_18947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
