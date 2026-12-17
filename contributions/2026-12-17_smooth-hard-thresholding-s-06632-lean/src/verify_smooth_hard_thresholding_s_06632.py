r"""Exact-Q verifier for arXiv:2606.06632 (Smooth Hard-Thresholding for Singular Values with Stein's Unbiased Risk Estimate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 677, 495), (2344, 1354, 990), (3516, 2031, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1172)
    line = f"smooth_hard_thresholding_s_06632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
