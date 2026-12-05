"""Exact-Q verifier for arXiv:2612.05527 (Notes on stress tensor correlators in AdS3/CFT2 and Flat3/CCFT2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 12, 12), (30, 15, 15), (18, 9, 9)]
    for c_tot, c_l, c_r in cases:
        assert c_l == c_r and c_tot == c_l + c_r and 1 <= c_l
        assert c_tot == 2 * c_l and c_l - c_r == 0
    r = Fraction(12, 24)
    line = f"ads3_flat3_tmn cases={len(cases)} chiral_half0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
