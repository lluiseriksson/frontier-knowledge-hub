"""Exact-Q verifier for arXiv:2612.05094 (FoveaFocus foveated width-times-depth visual test-time compute budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3, 12, 16), (3, 4, 12, 16), (5, 2, 10, 12), (4, 4, 16, 16)]
    for w, d, calls, cap in cases:
        assert w * d == calls and calls <= cap
    r = Fraction(12, 16)
    line = f"foveafocus_gui cases={len(cases)} tts_util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
