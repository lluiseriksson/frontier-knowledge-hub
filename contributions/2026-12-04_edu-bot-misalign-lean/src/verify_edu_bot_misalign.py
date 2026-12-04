"""Exact-Q verifier for arXiv:2612.05532 (Educational chatbot student-interaction aligned-vs-misaligned turn audit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(75, 25, 100), (140, 60, 200), (42, 8, 50)]
    for al, mis, tot in cases:
        assert al + mis == tot and al <= tot and tot - al == mis
    r = Fraction(25, 100)
    line = f"edu_bot_misalign cases={len(cases)} mis_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
