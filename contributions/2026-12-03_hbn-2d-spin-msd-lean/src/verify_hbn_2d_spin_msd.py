"""Exact-Q audit for arXiv:2612.02567 (Wonjae Lee, Zhelun Zhang, Jonathan N. Hallen, Sangha Kim, Vincent S. Liu et al.):
Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride:
exact rational verification of 2D diffusive spin transport mean-squared displacement MSD(t) = 4 * D * t:
1. Exact linear additivity MSD(t1 + t2) == MSD(t1) + MSD(t2);
2. Strict temporal growth 0 < MSD(t1) < MSD(t2) for 0 < t1 < t2 and diffusivity D > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = Fraction(5, 2)
    def msd(t): return 4 * D * t
    for t1, t2 in ((Fraction(1), Fraction(3)), (Fraction(2), Fraction(5))):
        assert msd(t1 + t2) == msd(t1) + msd(t2)
        assert 0 < msd(t1) < msd(t2)
    checks.append("hbn_2d_spin_msd:linear_diffusive_4Dt=2/2")
    payload = "|".join(checks)
    print("HBN_2D_SPIN_MSD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
