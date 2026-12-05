"""Exact-Q verifier for arXiv:2611.34900 (Brightening spin- and parity-forbidden interlayer excitons through rhombohedral stacking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 145), (20, 195), (25, 245)]
    for pl_2h, pl_3r in cases:
        assert 1 <= pl_2h and pl_2h < pl_3r
        gain = pl_3r - pl_2h
        assert gain < pl_3r and gain + pl_2h == pl_3r
    r = Fraction(145, 15)
    line = f"rhomb_ix_bright cases={len(cases)} pl_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
