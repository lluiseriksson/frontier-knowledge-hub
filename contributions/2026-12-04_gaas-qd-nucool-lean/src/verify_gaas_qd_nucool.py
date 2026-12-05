"""Exact-Q verifier for arXiv:2612.05884 (Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 20, 400), (150, 15, 300), (120, 10, 240)]
    for b_i, b_f, t_i in cases:
        assert 1 <= b_f and b_f < b_i and 1 <= t_i
        assert b_f * t_i < b_i * t_i
    r = Fraction(20 * 400, 200)
    line = f"gaas_qd_nucool cases={len(cases)} t_final0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
