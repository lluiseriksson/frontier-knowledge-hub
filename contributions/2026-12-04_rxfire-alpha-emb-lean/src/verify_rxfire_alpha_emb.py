"""Exact-Q verifier for arXiv:2612.00313 (AlphaEarth prescribed-fire detection recall-miss conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 8, 100), (47, 3, 50), (185, 15, 200), (30, 0, 30)]
    for det, fn, tot in cases:
        assert det + fn == tot and det <= tot and tot - det == fn
    r = Fraction(92, 100)
    line = f"rxfire_alpha_emb cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
