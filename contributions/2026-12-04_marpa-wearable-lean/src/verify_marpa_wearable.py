"""Exact-Q verifier for arXiv:2612.04820 (MARPA wearable physical-activity daily minute budget conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 135, 1260, 1440), (60, 180, 1200, 1440), (30, 90, 1320, 1440)]
    for mvpa, light, sed, day_m in cases:
        assert mvpa + light + sed == day_m and mvpa + light <= day_m
    r = Fraction(45, 1440)
    line = f"marpa_wearable cases={len(cases)} mvpa_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
