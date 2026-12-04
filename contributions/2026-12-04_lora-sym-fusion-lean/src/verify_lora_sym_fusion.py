"""Exact-Q verifier for arXiv:2612.05001 (LoRA fusion low-rank gauge-symmetry invariance (s*B)*(A/s) = B*A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(Fraction(3, 2), Fraction(4, 5), Fraction(5, 7)), (Fraction(7, 3), Fraction(-2, 5), Fraction(9, 4))]
    for s, b, a in cases:
        assert (b * s) * (a / s) == b * a
    r = Fraction(4, 5) * Fraction(5, 7)
    line = f"lora_sym_fusion cases={len(cases)} prod0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
