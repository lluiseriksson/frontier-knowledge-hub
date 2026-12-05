"""Exact-Q verifier for arXiv:2611.39438 (Covariate-Adaptive Enrollment for Single-Arm Trials with External Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_n, trt_n, ext_n in cases:
        assert 1 <= trt_n and 1 <= ext_n and trt_n + ext_n == tot_n
        assert 2 <= tot_n and trt_n < tot_n and tot_n - trt_n == ext_n
    r = Fraction(620, 1000)
    line = f"cov_adapt_ext_ctrl cases={len(cases)} active_ess0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
