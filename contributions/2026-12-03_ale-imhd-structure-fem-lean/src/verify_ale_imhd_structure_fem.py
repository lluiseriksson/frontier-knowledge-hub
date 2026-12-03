"""Exact-Q audit for arXiv:2612.03292 (Shitian Dong, Haiyan Su, Zongze Yang, Quan Zhao):
Structure-preserving ALE FEM for two-phase inductionless MHD flows:
exact backward-Euler unconditional kinetic-energy dissipation identity
2*(u1 - u0)*u1 = u1^2 - u0^2 + (u1 - u0)^2 and discrete divergence-free flux cancellation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Backward-Euler dissipation identity: u1 - u0 = -dt*nu*u1 => u1^2 - u0^2 = -(u1-u0)^2 - 2*dt*nu*u1^2 <= 0
    dt, nu = Fraction(1, 4), Fraction(2, 3)
    u0 = Fraction(5, 2)
    u1 = u0 / (1 + dt * nu)  # = (5/2) / (7/6) = 15/7
    assert u1 == Fraction(15, 7)
    assert u1**2 - u0**2 == -(u1 - u0)**2 - 2 * dt * nu * u1**2 < 0
    # Two adjacent div-free cells: internal face flux f_mid cancels exactly
    fL, fM, fR, fT1, fB1, fT2, fB2 = (Fraction(1), Fraction(3), Fraction(2),
                                       Fraction(1), Fraction(3), Fraction(2), Fraction(1))
    div1 = (fM - fL) + (fT1 - fB1)
    div2 = (fR - fM) + (fT2 - fB2)
    assert div1 == 0 and div2 == 0 and div1 + div2 == (fR - fL) + (fT1 + fT2 - fB1 - fB2) == 0
    checks.append(f"ale_imhd:u1={u1}<u0={u0},div_cancel=0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ALE_IMHD_STRUCTURE_FEM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
