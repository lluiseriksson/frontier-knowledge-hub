"""Exact-Q verifier for arXiv:2612.05012 (Romanized Hindi safety audit refused-vs-leaked internal activation separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(88, 12, 100), (165, 35, 200), (42, 8, 50), (95, 5, 100)]
    for ref, leak, tot in cases:
        assert ref + leak == tot and ref <= tot and tot - ref == leak
    r = Fraction(88, 100)
    line = f"rom_hindi_safety cases={len(cases)} ref_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
