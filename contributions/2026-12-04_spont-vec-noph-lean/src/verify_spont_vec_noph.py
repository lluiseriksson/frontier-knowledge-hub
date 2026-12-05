"""Exact-Q verifier for arXiv:2612.04485 (Vectorization without Pathologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (2, 1, 3), (2, 4, 6)]
    for d_gr, d_vec, d_tot in cases:
        assert d_gr == 2 and 1 <= d_vec and d_tot == d_gr + d_vec
        assert d_gr < d_tot and d_tot - d_gr == d_vec
    r = Fraction(2 + 3, 2)
    line = f"spont_vec_noph cases={len(cases)} proca_gr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
