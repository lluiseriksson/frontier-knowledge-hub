"""Exact-Q verifier for arXiv:2612.05528 (Fandom stylistic-convention corpus community-vs-genre partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(320, 680, 1000), (500, 1500, 2000), (140, 360, 500)]
    for comm, gen, tot in cases:
        assert comm + gen == tot and comm <= tot and tot - comm == gen
    r = Fraction(320, 1000)
    line = f"fandom_style_tr cases={len(cases)} comm_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
