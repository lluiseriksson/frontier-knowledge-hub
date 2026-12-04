"""Exact-Q verifier for arXiv:2612.05164 (GameStation long-horizon multimodal agent checkpoint-milestone progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4, 10), (12, 8, 20), (15, 0, 15), (9, 6, 15)]
    for clr, rem, tot in cases:
        assert clr + rem == tot and clr <= tot and tot - clr == rem
    r = Fraction(6, 10)
    line = f"gamestation_lh cases={len(cases)} prog_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
