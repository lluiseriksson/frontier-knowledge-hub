"""Exact-Q audit for arXiv:2612.01973 (Bryce Dixon, Calvin M. Hooper, Ian R. Hooper, Simon A. R. Horsley):
Revisiting "Edge States" in Photonic Time Crystals: The Role of Dispersion:
exact rational verification of temporal-interface scattering (time-refraction):
when permittivity jumps instantaneously from n1^2 to n2^2 (fixed k), continuity of D and B yields
forward/backward temporal transmission amplitudes t_f = (n1 + n2) / (2*n2), t_b = (n1 - n2) / (2*n2)
with exact algebraic invariant t_f^2 - t_b^2 == n1 / n2 (Minkowski-signature momentum conservation,
distinct from spatial Fresnel T + R == 1 energy conservation!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact temporal Fresnel amplitudes t_f = (n1 + n2)/(2*n2), t_b = (n1 - n2)/(2*n2):
    # Verify exact hyperbolic invariant t_f^2 - t_b^2 == n1 / n2 AND sum t_f + t_b == n1 / n2 (D continuity)
    # AND difference t_f - t_b == 1 (B continuity)!
    for n1, n2 in ((Fraction(1), Fraction(2)), (Fraction(3, 2), Fraction(5, 2)),
                   (Fraction(3), Fraction(1)), (Fraction(7, 2), Fraction(3, 2))):
        tf = (n1 + n2) / (2 * n2)
        tb = (n1 - n2) / (2 * n2)
        assert tf + tb == n1 / n2
        assert tf - tb == Fraction(1)
        assert tf * tf - tb * tb == n1 / n2
        # Energy amplification: |tf|^2 + |tb|^2 == (n1^2 + n2^2) / (2*n2^2) > n1 / n2 whenever n1 != n2!
        assert tf * tf + tb * tb > n1 / n2
    checks.append("ptc_temporal_fresnel:minkowski_inv=4/4,energy_noncons=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PTC_TEMPORAL_FRESNEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
