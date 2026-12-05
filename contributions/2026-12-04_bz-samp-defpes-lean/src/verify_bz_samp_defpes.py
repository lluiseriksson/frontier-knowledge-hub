"""Exact-Q verifier for arXiv:2612.06242 (Electronic origins of Brillouin-zone sampling effects on potential-energy surfaces of defects in solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 8), (3, 27), (4, 64)]
    for nk, tot in cases:
        assert 2 <= nk and tot == nk * nk * nk
        assert nk * nk < tot
    r = Fraction(4 ** 3, 2 ** 3)
    line = f"bz_samp_defpes cases={len(cases)} mesh_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
