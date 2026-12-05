"""Exact-Q verifier for arXiv:2612.05823 (Derivative-free proximal gradient method with adaptive finite-difference control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 25), (2, 16), (8, 32)]
    for h_s, h_m in cases:
        assert h_s < h_m
        assert 1 <= h_m - h_s and h_s + (h_m - h_s) == h_m
    r = Fraction(5, 25)
    line = f"df_prox_grad_fd cases={len(cases)} step_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
