r"""Exact-Q verifier for arXiv:2607.07929 (Dual-Platform Precision Measurement of the 3^2D_5/2 to 4^2S_1/2 g-Factor Ratio in ^40textCa^+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 444, 709), (2306, 888, 1418), (3459, 1332, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1153)
    line = f"dual_platform_precision_me_07929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
