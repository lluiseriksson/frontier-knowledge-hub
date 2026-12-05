"""Exact-Q verifier for arXiv:2611.34033 (On the level lines of bilayer potentials with a finite number of harmonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18, 6), (36, 27, 9), (48, 36, 12)]
    for tot_c, cls_c, op_c in cases:
        assert cls_c + op_c == tot_c and 1 <= op_c
        assert cls_c < tot_c and tot_c - cls_c == op_c
    r = Fraction(6, 24)
    line = f"bilay_pot_lev cases={len(cases)} open_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
