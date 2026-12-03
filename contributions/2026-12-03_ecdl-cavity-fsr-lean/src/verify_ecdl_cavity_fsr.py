"""Exact-Q audit for arXiv:2612.03946 (Anzal Memon, Peter van der Slot, Cristina Rimoldi, Mariangela Gioannini, Klaus Boller):
Modulation response of an integrated diode laser with narrowband intracavity feedback:
exact rational verification of extended-cavity Fabry-Perot free spectral range FSR = c / (2 * n * L):
extending the cavity length L_2 > L_1 (with positive index n > 0 and speed c > 0) STRICTLY reduces
the mode spacing FSR_2 < FSR_1 (narrowing linewidth via extended photon lifetime!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c = Fraction(300)  # mm * GHz
    n = Fraction(3, 2)
    Ls = [Fraction(1), Fraction(5), Fraction(10), Fraction(25)]
    fsrs = [c / (2 * n * L) for L in Ls]
    for i in range(len(fsrs) - 1):
        assert 0 < fsrs[i + 1] < fsrs[i]
    assert fsrs[0] == Fraction(100) and fsrs[2] == Fraction(10)
    checks.append("ecdl_cavity_fsr:inverse_L_mono=3/3,exact_vals=2/2")
    payload = "|".join(checks)
    print("ECDL_CAVITY_FSR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
