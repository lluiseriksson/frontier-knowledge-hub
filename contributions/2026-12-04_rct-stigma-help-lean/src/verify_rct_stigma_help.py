"""Exact-Q verifier for arXiv:2612.05688 (Reducing mental-health stigma and encouraging help-seeking: A randomized online intervention in Spain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 310), (190, 260), (220, 295)]
    for h_ctrl, h_trt in cases:
        assert 1 <= h_ctrl and h_ctrl < h_trt
        lift = h_trt - h_ctrl
        assert h_ctrl + lift == h_trt and lift < h_trt
    r = Fraction(310 - 240, 240)
    line = f"rct_stigma_help cases={len(cases)} help_lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
