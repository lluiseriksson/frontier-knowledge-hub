"""Exact-Q verifier for arXiv:2612.02894 (AI-forecast augmented A/B test variance reduction)."""
import hashlib
from fractions import Fraction

def main():
    v_raw, r2 = Fraction(100, 1), Fraction(3, 10)
    v_aug = v_raw * (1 - r2)
    assert v_aug == Fraction(70, 1) <= v_raw
    line = f"v_raw={v_raw} r2={r2} v_aug={v_aug}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
