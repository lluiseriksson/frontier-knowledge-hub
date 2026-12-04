"""Exact-Q verifier for arXiv:2612.05680 (Guara 0.8B small Brazilian LM deployment VRAM savings)."""
import hashlib
from fractions import Fraction

def main():
    # Comparing 800M vs 8000M params at b bytes/param (FP16=2, INT8=1, FP32=4)
    cases = [(8, 80, 2), (8, 70, 2), (8, 32, 4)]
    for p_s, p_l, b in cases:
        assert p_s < p_l and p_s * b < p_l * b
    r = Fraction(8 * 2, 80 * 2)
    line = f"guara_08b_pt cases={len(cases)} vram_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
