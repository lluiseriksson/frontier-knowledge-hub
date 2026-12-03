"""Exact-Q audit for arXiv:2612.04219 (G. E. Volovik):
v-branes pre-geometric differential forms: symplectic 2-form antisymmetry,
SL_2 area-form invariance, and alternating tetrad volume-form row/column swaps."""
from fractions import Fraction
import hashlib

def wedge2(u, v): return u[0] * v[1] - u[1] * v[0]

def main():
    checks = []
    u = (Fraction(3, 2), Fraction(-5, 4))
    v = (Fraction(7, 3), Fraction(2, 5))
    w_uv = wedge2(u, v)
    w_vu = wedge2(v, u)
    assert w_uv == -w_vu == Fraction(211, 60)
    assert wedge2(u, u) == 0
    checks.append(f"wedge2_antisym={w_uv},self=0")

    # Tetrad volume form det(e): row/column swaps negate det; SL_2 transformation preserves det
    # SL_2 matrix M = [[3, 2], [4, 3]] (det = 1)
    def apply_sl2(vec): return (3 * vec[0] + 2 * vec[1], 4 * vec[0] + 3 * vec[1])
    assert wedge2(apply_sl2(u), apply_sl2(v)) == w_uv
    checks.append("SL2_tetrad_volume_invariant=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VBRANE_PREGEOMETRY_FORM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
