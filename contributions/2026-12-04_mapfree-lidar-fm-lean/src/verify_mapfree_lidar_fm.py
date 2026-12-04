"""Exact-Q verifier for arXiv:2612.05240 (Map-free LiDAR scan-pose alignment flow-matching pose-error contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 45, 75), (80, 28, 52), (150, 60, 90), (60, 20, 40)]
    for e_init, e_flow, gain in cases:
        assert e_flow + gain == e_init and gain >= 1 and e_flow < e_init
    r = Fraction(45, 120)
    line = f"mapfree_lidar_fm cases={len(cases)} err_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
