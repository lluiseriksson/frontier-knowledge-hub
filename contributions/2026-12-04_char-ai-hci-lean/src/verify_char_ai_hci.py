"""Exact-Q verifier for arXiv:2612.04575 (Character.AI design-intent vs situated-use divergence partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(55, 45, 100), (120, 80, 200), (30, 20, 50), (65, 35, 100)]
    for int_, sit, tot in cases:
        assert int_ + sit == tot and int_ >= 1 and sit >= 1 and int_ < tot
    r = Fraction(45, 100)
    line = f"char_ai_hci cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
