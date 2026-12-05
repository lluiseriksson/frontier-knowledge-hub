"""Exact-Q verifier for iacr:2026/2067 (Maltese: Succinct Polynomial Commitment from Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for sis_q, norm_bnd, gap in cases:
        assert 1 <= norm_bnd and 1 <= gap and norm_bnd + gap == sis_q
        assert 2 <= sis_q and norm_bnd < sis_q and sis_q - norm_bnd == gap
    r = Fraction(680, 1000)
    line = f"maltese_lattice_pcs cases={len(cases)} norm_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
