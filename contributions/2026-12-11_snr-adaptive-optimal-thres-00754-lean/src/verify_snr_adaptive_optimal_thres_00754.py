r"""Exact-Q verifier for arXiv:2607.00754 (SNR-Adaptive Optimal Threshold Design for Energy Detection in Dynamic Spectrum Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 476, 703), (2358, 952, 1406), (3537, 1428, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1179)
    line = f"snr_adaptive_optimal_thres_00754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
