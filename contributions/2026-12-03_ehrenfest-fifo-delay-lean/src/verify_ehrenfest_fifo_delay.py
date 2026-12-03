"""Exact-Q audit for arXiv:2612.02963 (Hsin-Yao Feng, Yu-Chun Li, Shih-Chieh Wang, Wen-Jong Ma):
Delay kinetics of the Ehrenfest urn with FIFO memory:
exact doubled Kimura diffusion 2*m*(1 - m)/L^2 bounded by 1/(2*L^2) with equality at m = 1/2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Doubled effective diffusion D_eff(m) = 2*m*(1 - m) / L^2 for buffer length L = 10
    L = Fraction(10)
    D_max = Fraction(1, 2) / (L * L)
    for m in [Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(7, 10), Fraction(1)]:
        D_eff = 2 * m * (1 - m) / (L * L)
        assert 0 <= D_eff <= D_max
        assert D_max - D_eff == 2 * (Fraction(1, 2) - m)**2 / (L * L)
    checks.append(f"ehrenfest_fifo_Dmax={D_max},kimura_bound=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EHRENFEST_FIFO_DELAY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
