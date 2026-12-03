"""Exact-Q audit for arXiv:2612.02032 (Yunliang Ren, Hoernisa Iminniyaz, Xiaofeng Yang, Xuwei Zhang, Jianfeng Meng):
Studies on clustering of dynamical dark energy:
exact rational verification of Chevallier-Polarski-Linder (CPL) equation of state w(a) = w0 + wa * (1 - a):
at present epoch a == 1, w(1) == w0 identically; at early epoch a == 0, w(0) == w0 + wa identically;
and at scale factor a = 1/2, w(1/2) equals the exact midpoint (w(0) + w(1)) / 2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for w0, wa in ((Fraction(-9, 10), Fraction(-3, 10)), (Fraction(-1), Fraction(0)), (Fraction(-4, 5), Fraction(-2, 5))):
        w = lambda a: w0 + wa * (1 - a)
        assert w(Fraction(1)) == w0
        assert w(Fraction(0)) == w0 + wa
        assert 2 * w(Fraction(1, 2)) == w(Fraction(0)) + w(Fraction(1))
    checks.append("cpl_dark_energy:exact_boundary_midpoint=3/3")
    payload = "|".join(checks)
    print("CPL_DARK_ENERGY:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
