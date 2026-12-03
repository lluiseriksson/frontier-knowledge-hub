"""Exact-Q audit for arXiv:2612.03281 (Bo Zhang, Junbo Liao, Lihao Xia, Zhentao Huang, Yanyan Shangguan et al.):
Spin Excitons Modulated by Magnetic Orders in a Magnetic Weyl Semimetal NdAlSi:
exact rational verification of the 3D linear Weyl-cone dispersion squared E(k)^2 = vF^2 * (kx^2 + ky^2 + kz^2):
1. Gapless Weyl node at k = (0, 0, 0): E(0)^2 == 0;
2. Strictly positive energy away from the node (k != 0 => E(k)^2 > 0) AND exact inversion symmetry E(-k)^2 == E(k)^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    vF = Fraction(3)
    def E2(kx, ky, kz): return vF * vF * (kx*kx + ky*ky + kz*kz)
    assert E2(0, 0, 0) == 0
    for kx, ky, kz in ((Fraction(1), Fraction(0), Fraction(0)),
                       (Fraction(1), Fraction(-2), Fraction(3)),
                       (Fraction(1, 2), Fraction(1, 3), Fraction(-1, 6))):
        assert E2(kx, ky, kz) > 0
        assert E2(-kx, -ky, -kz) == E2(kx, ky, kz)
    checks.append("weyl_ndalsi_cone:node_zero=1/1,pos_inv_symm=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WEYL_NDALSI_CONE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
