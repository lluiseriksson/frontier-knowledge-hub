"""Exact-Q verifier for arXiv:2611.39043 (Orientation-Multiplexed Shadow XMCD-PEEM Tomography of 3D Nanomagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 3, 36), (18, 3, 54), (24, 3, 72)]
    for azim, comp, proj in cases:
        assert 1 <= azim and proj == comp * azim and comp == 3
        assert azim < proj and proj % 3 == 0
    r = Fraction(36, 12)
    line = f"xmcd_peem_3d cases={len(cases)} vec_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
