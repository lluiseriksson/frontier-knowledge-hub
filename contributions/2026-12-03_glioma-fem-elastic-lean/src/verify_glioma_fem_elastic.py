"""Exact-Q verifier for arXiv:2612.04068 (Glioma FEM elastic strain energy & stiffness scaling)."""
import hashlib
from fractions import Fraction

def main():
    e_healthy, e_tumor = Fraction(2, 1), Fraction(7, 1)  # kPa
    eps = Fraction(1, 20)
    u_healthy = e_healthy * eps * eps / 2
    u_tumor = e_tumor * eps * eps / 2
    assert u_healthy < u_tumor
    assert e_tumor * (2 * eps) ** 2 / 2 == 4 * u_tumor
    line = f"U_healthy={u_healthy} U_tumor={u_tumor} quad_doubling=4x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
