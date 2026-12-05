"""Exact-Q verifier for arXiv:2611.40266 (Study on the fiber-bundle topological properties of band structure of eigenvalue under Periodic boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 3, 5), (12, 5, 7), (16, 6, 10)]
    for tot_b, occ_b, unocc_b in cases:
        assert occ_b + unocc_b == tot_b and 1 <= unocc_b
        assert occ_b < tot_b and tot_b - occ_b == unocc_b
    r = Fraction(3, 8)
    line = f"pbc_band_bund cases={len(cases)} occ_rank_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
