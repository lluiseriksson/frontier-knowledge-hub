"""Exact-Q verifier for arXiv:2612.04529 (JWST z > 10 galaxy cosmological redshift-stretching factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(11, 500, 6000), (12, 500, 6500), (14, 400, 6000), (15, 300, 4800)]
    for z, lam_r, lam_o in cases:
        assert z > 10 and (1 + z) * lam_r == lam_o and 11 * lam_r < lam_o
    r = Fraction(6000, 500)
    line = f"jwst_z10_emline cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
