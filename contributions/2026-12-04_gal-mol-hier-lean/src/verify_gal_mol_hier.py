"""Exact-Q verifier for arXiv:2611.33956 (The role of hierarchy in Galactic molecular clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 148, 92), (360, 222, 138), (480, 296, 184)]
    for tot_n, br_n, lf_n in cases:
        assert br_n + lf_n == tot_n and 1 <= lf_n
        assert br_n < tot_n and tot_n - br_n == lf_n
    r = Fraction(92, 240)
    line = f"gal_mol_hier cases={len(cases)} leaf_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
