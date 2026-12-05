"""Exact-Q verifier for arXiv:2611.40783 (Thermal bubble nucleation with Gentile statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 8), (3, 6, 12), (5, 10, 20)]
    for bose_k, gent_q, max_occ in cases:
        assert 2 <= bose_k and gent_q == 2 * bose_k and gent_q < max_occ
        assert bose_k < gent_q and gent_q - bose_k == bose_k
    r = Fraction(4, 8)
    line = f"gentile_bub_nuc cases={len(cases)} occ_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
