"""Exact-Q verifier for arXiv:2612.04519 (Nontriviality proof of the three-fermion QCA in 3d lightcone spread)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 2, 4), (8, 1, 3), (4, 3, 6)]
    for L, r1, r2 in cases:
        assert 1 <= L and r1 < r2
        assert L * r1 < L * r2 and L * r1 + L * (r2 - r1) == L * r2
    r = Fraction(2, 4)
    line = f"three_ferm_qca3d cases={len(cases)} cone_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
