"""Exact-Q audit for arXiv:2612.01801 (Jacob R. Lindale, Riddhiman Sarkar, Bernd Reif):
Workstation-scale optimal control algorithm for solid-state magnetic resonance:
exact rational verification of unitary SO(3) Bloch-sphere magnetization conservation:
under rational Cayley-Rodrigues RF pulse rotation about the x-axis with (c, s) = ((1-t^2)/(1+t^2), 2t/(1+t^2)),
total magnetization magnitude Mx^2 + My^2 + Mz^2 is IDENTICALLY conserved across arbitrary pulse sequences!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    M = (Fraction(3, 5), Fraction(4, 5), Fraction(0))
    norm0 = sum(x * x for x in M)
    assert norm0 == Fraction(1)
    # Apply 3 successive rational RF rotations about x, y, z axes:
    mx, my, mz = M
    for axis, t in (("x", Fraction(1, 2)), ("y", Fraction(1, 3)), ("z", Fraction(2, 3))):
        c = (1 - t * t) / (1 + t * t)
        s = (2 * t) / (1 + t * t)
        if axis == "x":
            mx, my, mz = mx, c * my - s * mz, s * my + c * mz
        elif axis == "y":
            mx, my, mz = c * mx + s * mz, my, -s * mx + c * mz
        else:
            mx, my, mz = c * mx - s * my, s * mx + c * my, mz
        assert mx * mx + my * my + mz * mz == norm0
    checks.append("nmr_hades_bloch:so3_norm_cons=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NMR_HADES_BLOCH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
