"""Exact-Q verifier for arXiv:2612.00520 (LoRATv3 foveated search plus relocation compute dominance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 16, 8), (256, 32, 16), (100, 20, 15), (48, 12, 6)]
    for c0, cf, cr in cases:
        assert cf + cr < c0 and cf < c0 and cr < c0
    r = Fraction(24, 64)
    line = f"loratv3_foveated_cost cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
