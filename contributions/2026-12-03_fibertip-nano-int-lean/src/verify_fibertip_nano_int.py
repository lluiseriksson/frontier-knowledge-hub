"""Exact-Q audit for arXiv:2612.02094 (Elise A. B. Burns, Sean P. Bommer, Jack A. Smith, Benoit Guilhabert, Christopher Panuski et al.):
Transfer-printed suspended nanophotonic devices on optical fibre-tips:
exact rational verification of nanophotonic optical-intensity concentration I = P / A:
for fixed guided optical power P > 0, confining light into a tighter high-index mode area
(0 < A1 < A2) strictly amplifies local sensing intensity P / A1 > P / A2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    P = Fraction(10)  # mW
    for A1, A2 in ((Fraction(1, 10), Fraction(10)), (Fraction(1, 4), Fraction(4)), (Fraction(1), Fraction(50))):
        assert 0 < P / A2 < P / A1
    checks.append("fibertip_nano_int:mode_area_boost=3/3")
    payload = "|".join(checks)
    print("FIBERTIP_NANO_INT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
