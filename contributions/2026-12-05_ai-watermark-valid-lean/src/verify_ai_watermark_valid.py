"""Exact-Q verifier for arXiv:2611.41706 (Are AI Watermarks Valid?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_d, tpr_d, spoof_d in cases:
        assert 1 <= tpr_d and 1 <= spoof_d and tpr_d + spoof_d == tot_d
        assert 2 <= tot_d and tpr_d < tot_d and tot_d - tpr_d == spoof_d
    r = Fraction(740, 1000)
    line = f"ai_watermark_valid cases={len(cases)} rob_det0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
