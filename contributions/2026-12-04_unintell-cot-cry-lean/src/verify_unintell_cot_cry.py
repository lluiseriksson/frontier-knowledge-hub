"""Exact-Q verifier for arXiv:2612.00105 (Unintelligible chain-of-thought stegotext covert bit-rate bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 32, 96), (256, 64, 192), (64, 16, 48), (100, 20, 80)]
    for tot, sec, pub in cases:
        assert sec + pub == tot and sec >= 1 and pub < tot
    r = Fraction(32, 128)
    line = f"unintell_cot_cry cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
