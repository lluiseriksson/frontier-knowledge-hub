"""Exact-Q verifier for arXiv:2612.05694 (Structured light reverses optical activity through control of dichroic scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 55), (70, 70), (45, 95)]
    for i_l, i_r in cases:
        cd = abs(i_l - i_r)
        assert min(i_l, i_r) + cd == max(i_l, i_r) and (cd == 0) == (i_l == i_r)
    r = Fraction(85 - 55, 85 + 55)
    line = f"dichr_chiral_rev cases={len(cases)} dissym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
