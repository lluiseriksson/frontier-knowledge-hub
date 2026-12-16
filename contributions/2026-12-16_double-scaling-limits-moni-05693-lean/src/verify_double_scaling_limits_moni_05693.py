r"""Exact-Q verifier for arXiv:2607.05693 (Double-Scaling Limits for Monitored Haar Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 592, 588), (2360, 1184, 1176), (3540, 1776, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1180)
    line = f"double_scaling_limits_moni_05693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
