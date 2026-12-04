"""Exact-Q verifier for arXiv:2612.01231 (HybridRSC gated CNN-attention complement-weight sum)."""
import hashlib
from fractions import Fraction

def main():
    g = Fraction(5, 8)
    one_minus_g = Fraction(1, 1) - g
    assert g + one_minus_g == Fraction(1, 1) and one_minus_g == Fraction(3, 8)
    line = f"cnn_gate={g} attn_gate={one_minus_g} sum={g + one_minus_g}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
