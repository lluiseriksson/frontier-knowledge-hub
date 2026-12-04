"""Exact-Q verifier for arXiv:2612.02033 (Multimodal ISAC inverse-variance fusion)."""
import hashlib
from fractions import Fraction

def main():
    vw, vs = Fraction(4, 1), Fraction(6, 1)
    vf = (vw * vs) / (vw + vs)
    assert vf == Fraction(12, 5) < min(vw, vs)
    assert Fraction(1, 1) / vf == Fraction(1, 1) / vw + Fraction(1, 1) / vs
    line = f"vw={vw} vs={vs} vf={vf} prec_gain={vw / vf}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
