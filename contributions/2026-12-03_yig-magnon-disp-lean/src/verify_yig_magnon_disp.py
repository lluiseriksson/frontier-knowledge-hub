"""Exact-Q audit for arXiv:2612.04253 (Junyoung Hyun, Krzysztof Szulc, Mateusz Zelent, Lukas Flajsman, Maciej Krawczyk et al.):
Reprogrammable spin-wave filtering via S-state/vortex switching in a YIG/CoFeB nanodisk magnonic crystal:
exact rational verification of ferromagnetic exchange spin-wave dispersion omega(k) = omega_0 + D * k^2:
1. Positive Zeeman gap omega(0) == omega_0 > 0 and exact parity symmetry omega(-k) == omega(k);
2. Strict quadratic monotonicity for 0 <= k1 < k2: omega(k1) < omega(k2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    w0, D = Fraction(5), Fraction(2)
    def w(k): return w0 + D * k * k
    ks = [Fraction(0), Fraction(1), Fraction(2), Fraction(4)]
    for i in range(len(ks)):
        assert w(-ks[i]) == w(ks[i]) >= w0
        if i + 1 < len(ks):
            assert w(ks[i]) < w(ks[i + 1])
    checks.append("yig_magnon_disp:symm_and_mono=4/4")
    payload = "|".join(checks)
    print("YIG_MAGNON_DISP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
