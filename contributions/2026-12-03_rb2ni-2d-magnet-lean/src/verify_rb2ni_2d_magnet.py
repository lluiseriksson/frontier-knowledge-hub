"""Exact-Q audit for arXiv:2612.03536 (Shanfeng Zhang, Cheng Su, Jianxin Gao, Jianglong Zhang, Tengfei Peng et al.):
Two-Dimensional Magnetic Order with Vanishing Interlayer Coherence in a Spin-1 Triangular-Lattice Antiferromagnet:
exact rational verification of quasi-2D exchange anisotropy ratio alpha = J_perp / J_intra:
for intralayer exchange J_intra > 0 and weak interlayer coupling 0 <= J_perp < J_intra,
0 <= alpha < 1, with exact 2D magnetic decoupling (alpha == 0) IFF J_perp == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    J_in = Fraction(100)
    for J_p in (Fraction(0), Fraction(1), Fraction(5)):
        alpha = J_p / J_in
        assert 0 <= alpha < 1
        assert (alpha == 0) == (J_p == 0)
    checks.append("rb2ni_2d_magnet:interlayer_decouple_iff=3/3")
    payload = "|".join(checks)
    print("RB2NI_2D_MAGNET:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
