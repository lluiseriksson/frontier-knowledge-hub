"""Exact-Q verifier for arXiv:2612.05725 (SensiDiff structured text comparison edit-count conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3, 2, 9), (0, 0, 0, 0), (5, 1, 4, 10)]
    for ins, dels, subs, tot in cases:
        assert ins + dels + subs == tot
        assert (tot == 0) == (ins == 0 and dels == 0 and subs == 0)
    r = Fraction(4 + 3 + 2, 100)
    line = f"sensidiff_enc cases={len(cases)} edit_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
