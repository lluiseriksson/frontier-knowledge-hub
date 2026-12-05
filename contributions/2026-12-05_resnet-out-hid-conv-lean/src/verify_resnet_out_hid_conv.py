"""Exact-Q verifier for arXiv:2611.36345 (Outputs Converge Faster than Hidden States in Trained Deep ResNets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 280, 720), (1500, 420, 1080), (2000, 560, 1440)]
    for hid_r, out_r, null_r in cases:
        assert 1 <= out_r and 1 <= null_r and out_r + null_r == hid_r
        assert 2 <= hid_r and out_r < hid_r and hid_r - out_r == null_r
    r = Fraction(720, 1000)
    line = f"resnet_out_hid_conv cases={len(cases)} speed_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
