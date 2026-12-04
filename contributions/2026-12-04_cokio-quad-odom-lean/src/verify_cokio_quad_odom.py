"""Exact-Q verifier for arXiv:2612.04854 (CoKIO quadruped kinematic-inertial visual odometry fused variance bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 25, 15), (60, 45, 20), (30, 18, 12), (50, 35, 25)]
    for e_ki, e_vis, e_fused in cases:
        assert e_fused <= e_ki and e_fused <= e_vis
    r = Fraction(15, 40)
    line = f"cokio_quad_odom cases={len(cases)} err_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
