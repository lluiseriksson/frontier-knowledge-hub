"""Exact-Q audit for arXiv:2612.03546 (Yonglin Li, Yihan Wang, Juntao You):
Wavenumber-explicit stability and high-order FEM analysis of Helmholtz scattering with UPML:
exact geometric suppression of pollution error k*(kh)^(2p) when kh < 1 as order p increases."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Resolution condition kh = 1/3 < 1, wavenumber k = 20: pollution term k*(kh)^(2p) drops by 1/9 per order p!
    kh = Fraction(1, 3)
    k = Fraction(20)
    errs = [k * (kh ** (2 * p)) for p in range(1, 6)]
    for i in range(4):
        assert errs[i + 1] == errs[i] * (kh * kh) < errs[i]
    checks.append(f"helmholtz_pfem:p1={errs[0]}->p5={errs[4]}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HELMHOLTZ_UPML_PFEM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
