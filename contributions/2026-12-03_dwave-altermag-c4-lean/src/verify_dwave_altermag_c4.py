"""Exact-Q audit for arXiv:2612.02414 (Mohsen Yarmohammadi, James K. Freericks, Jairo Sinova):
Optopiezo-anomalous Hall effect: Diagnosing altermagnets:
exact rational verification of 2D d-wave altermagnetic spin splitting Delta(kx, ky) = t_J * (kx^2 - ky^2):
1. Exact C4-rotation antisymmetry: Delta(-ky, kx) == -Delta(kx, ky) -> Brillouin-zone sum of C4 orbits
   vanishes IDENTICALLY (Delta(kx, ky) + Delta(-ky, kx) == 0 -> ZERO net magnetization!);
2. Exact inversion evenness: Delta(-kx, -ky) == +Delta(kx, ky);
3. Nodal diagonals: Delta(k, k) == Delta(k, -k) == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tJ = Fraction(3)
    def dE(kx, ky): return tJ * (kx * kx - ky * ky)
    for kx, ky in ((Fraction(2), Fraction(1)), (Fraction(3), Fraction(-1)), (Fraction(4), Fraction(2))):
        assert dE(-ky, kx) == -dE(kx, ky)
        assert dE(kx, ky) + dE(-ky, kx) == 0
        assert dE(-kx, -ky) == dE(kx, ky)
    for k in (Fraction(-3), Fraction(0), Fraction(2), Fraction(5)):
        assert dE(k, k) == 0 and dE(k, -k) == 0
    checks.append("dwave_altermag_c4:c4_odd_zero_mag=3/3,inv_even=3/3,nodes=8/8")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DWAVE_ALTERMAG_C4:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
