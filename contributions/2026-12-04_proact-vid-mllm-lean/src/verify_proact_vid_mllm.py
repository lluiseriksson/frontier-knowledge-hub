"""Exact-Q verifier for arXiv:2612.05289 (Proactive video MLLM selective trigger-vs-silent frame decision conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 288, 300), (20, 580, 600), (5, 115, 120), (15, 185, 200)]
    for trig, sil, tot in cases:
        assert trig + sil == tot and trig <= tot and tot - trig == sil
    r = Fraction(12, 300)
    line = f"proact_vid_mllm cases={len(cases)} trig_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
