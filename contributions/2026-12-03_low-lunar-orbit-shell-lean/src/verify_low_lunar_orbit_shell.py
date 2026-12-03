"""Exact-Q audit for arXiv:2612.03360 (Fu-Yuen Hsiao, Kaiti Wang, Wei-Cheng Chou):
Maintenance-free low lunar orbit altitude-shell coverage:
exact perilune/apolune shell enclosure, radial span 2*a*e >= h_max - h_min
necessary coverage condition, and perilune safety margin."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Moon mean radius R_M = 1737 km; target shell [50, 200] km -> radii [1787, 1937] km
    R_M = Fraction(1737)
    h_min, h_max = Fraction(50), Fraction(200)
    # Orbit semi-major axis a = 1862 km, eccentricity e = 75/1862 -> r_p = 1787, r_a = 1937
    a = Fraction(1862)
    e = Fraction(75, 1862)
    r_p, r_a = a * (1 - e), a * (1 + e)
    assert r_p - R_M == h_min and r_a - R_M == h_max
    assert r_a - r_p == 2 * a * e == h_max - h_min == Fraction(150)
    # Near-side tesseral 35 km offset still leaves positive perilune margin above surface (50 - 35 = 15 km > 0)
    margin = (r_p - R_M) - Fraction(35)
    assert margin == Fraction(15) > 0
    checks.append(f"lunar_shell=[{r_p-R_M},{r_a-R_M}],span={r_a-r_p},margin={margin}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LOW_LUNAR_ORBIT_SHELL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
