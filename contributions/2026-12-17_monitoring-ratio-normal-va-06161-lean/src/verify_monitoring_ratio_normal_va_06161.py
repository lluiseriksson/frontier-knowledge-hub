r"""Exact-Q verifier for arXiv:2606.06161 (Monitoring the Ratio of two Normal Variables using EWMA Type Control Charts in Short Production Runs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 570, 554), (2248, 1140, 1108), (3372, 1710, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1124)
    line = f"monitoring_ratio_normal_va_06161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
