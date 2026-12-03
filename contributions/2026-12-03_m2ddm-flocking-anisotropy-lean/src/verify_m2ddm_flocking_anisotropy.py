"""Exact-Q audit for arXiv:2612.02085 (Finn Dawson, Oscar de Wit, Joseph Hansell et al.):
Multi-multi-DDM (m^2DDM) flocking directional anisotropy without object tracking:
exact 2-agent Vicsek polarization bound ||v1 + v2||^2 <= 2*(||v1||^2 + ||v2||^2),
with equality iff v1 == v2 (perfectly aligned flock)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two agents moving in 2D with velocities v1, v2:
    # 2*(||v1||^2 + ||v2||^2) - ||v1 + v2||^2 == ||v1 - v2||^2 >= 0!
    v1 = (Fraction(3, 5), Fraction(4, 5))
    v2_aligned = (Fraction(3, 5), Fraction(4, 5))
    v2_mis = (Fraction(4, 5), Fraction(-3, 5))
    for v2, expect_gap in [(v2_aligned, Fraction(0)), (v2_mis, Fraction(2))]:
        s2 = (v1[0] + v2[0])**2 + (v1[1] + v2[1])**2
        n2 = (v1[0]**2 + v1[1]**2) + (v2[0]**2 + v2[1]**2)
        d2 = (v1[0] - v2[0])**2 + (v1[1] - v2[1])**2
        assert 2 * n2 - s2 == d2 == expect_gap >= 0
    checks.append("m2ddm_flocking_polarization:aligned_gap=0,orth_gap=2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("M2DDM_FLOCKING_ANISOTROPY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
