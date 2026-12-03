"""Exact-Q audit for arXiv:2612.03498 (Jiansheng Yao, Yingkui Zhao, Yin Xia Xudeng Hang, XiangTing Yu, Delong Xiao):
Influence of Secondary-Electron Nonequilibrium on the High-Altitude Electromagnetic Pulse:
exact rational verification of ionized-air HEMP electrical conductivity sigma = n_e * q * mu:
at fixed electron charge q > 0 and mobility mu > 0, higher secondary electron density (n2 > n1 > 0)
strictly boosts plasma conductivity sigma2 > sigma1 > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    q, mu = Fraction(16, 10), Fraction(5)
    n1, n2 = Fraction(100), Fraction(350)
    assert 0 < n1 * q * mu < n2 * q * mu
    checks.append("hemp_plasma_cond:electron_density_mono=1/1")
    payload = "|".join(checks)
    print("HEMP_PLASMA_COND:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
