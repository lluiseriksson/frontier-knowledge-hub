"""Exact-Q verifier for arXiv:2612.00218 (Standard Model hypercharge SU(3)^2*U(1), SU(2)^2*U(1), grav^2*U(1) & U(1)^3 exact anomaly cancellation)."""
import hashlib

def main():
    # Scaled by 6 (integer left-handed Weyl charges): Q=+1 (6x), u^c=-4 (3x), d^c=+2 (3x), L=-3 (2x), e^c=+6 (1x)
    yQ, yu, yd, yL, ye = 1, -4, 2, -3, 6
    su3_u1 = 2 * yQ + yu + yd
    su2_u1 = 3 * yQ + yL
    grav_u1 = 6 * yQ + 3 * yu + 3 * yd + 2 * yL + ye
    u1_cube = 6 * (yQ ** 3) + 3 * (yu ** 3) + 3 * (yd ** 3) + 2 * (yL ** 3) + (ye ** 3)
    assert su3_u1 == 0 and su2_u1 == 0 and grav_u1 == 0 and u1_cube == 0
    line = f"su3_u1={su3_u1} su2_u1={su2_u1} grav_u1={grav_u1} u1_cube={u1_cube}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
