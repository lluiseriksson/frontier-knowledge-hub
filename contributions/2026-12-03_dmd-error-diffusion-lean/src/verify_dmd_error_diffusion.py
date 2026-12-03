"""Exact-Q audit for arXiv:2612.03763 (Edvinas Gvozdiovas, Ian B. Spielman):
Optimization of error diffusion for digital micromirror devices:
exact rational verification of Floyd-Steinberg error-diffusion brightness conservation:
kernel weights (7/16, 3/16, 5/16, 1/16) sum to EXACTLY 1, so diffusing quantization error
e = I_target - Q across the four downstream neighbors conserves total integrated optical intensity!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    weights = (Fraction(7, 16), Fraction(3, 16), Fraction(5, 16), Fraction(1, 16))
    assert sum(weights) == 1
    for I, Q in ((Fraction(5, 8), Fraction(1)), (Fraction(3, 10), Fraction(0)), (Fraction(1, 2), Fraction(1))):
        e = I - Q
        assert Q + sum(w * e for w in weights) == I
    checks.append("dmd_error_diffusion:floyd_steinberg_conservation=3/3")
    payload = "|".join(checks)
    print("DMD_ERROR_DIFFUSION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
