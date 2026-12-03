"""Exact-Q audit for arXiv:2612.02274 (Alshammari, Alshammari, Rizwan, Jawarneh, Asad):
Universal Thermodynamic Topology for Lorentz-Violating and Nonlinear-Electrodynamics Black Holes:
exact rational verification of the universal metric function f(r) = A - 2*M/r + B/r^2 (A > 0):
horizons r_+- = (M +- sqrt(M^2 - A*B)) / A depend ONLY on the universal discriminant
Delta = M^2 - A*B >= 0, with exact Vieta invariants r_+ + r_- == 2*M/A and r_+ * r_- == B/A!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact universal metric f(r) = A - 2*M/r + B/r^2 on rational parameter sets with M^2 - A*B = S^2:
    # (A=2, M=5, B=8 -> 25 - 16 = 9 = 3^2 -> r_+=4, r_-=1);
    # (A=3, M=7, B=15 -> 49 - 45 = 4 = 2^2 -> r_+=3, r_-=5/3)!
    cases = [(Fraction(2), Fraction(5), Fraction(8), Fraction(3)),
             (Fraction(3), Fraction(7), Fraction(15), Fraction(2)),
             (Fraction(1), Fraction(5), Fraction(9), Fraction(4))]
    for A, M, B, S in cases:
        assert M * M - A * B == S * S
        rp, rm = (M + S) / A, (M - S) / A
        assert rp + rm == 2 * M / A and rp * rm == B / A
        for r in (rp, rm):
            assert A - 2 * M / r + B / (r * r) == 0
    checks.append("lv_modmax_bh_univ:vieta_and_roots=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LV_MODMAX_BH_UNIV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
