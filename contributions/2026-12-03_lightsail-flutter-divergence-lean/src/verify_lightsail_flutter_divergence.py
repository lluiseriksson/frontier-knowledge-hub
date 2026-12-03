"""Exact-Q audit for arXiv:2612.02138 (Alexander Itin):
Laser-driven nanophotonic lightsail stiffness-matrix stability map:
divergence threshold (det K = 0) vs non-conservative flutter mode-merging
threshold ((k1 - k2)^2 - 4*a^2 = 0)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Non-conservative 2-mode stiffness matrix K = [[k1, c + a], [c - a, k2]]
    # Characteristic discriminant Delta = (k1 - k2)^2 + 4*(c^2 - a^2)
    # Flutter occurs when Delta < 0 (complex-conjugate eigenvalues, mode merging!)
    k1, k2 = Fraction(5), Fraction(1)  # (k1 - k2)^2 = 16
    c = Fraction(0)
    # Stable below flutter threshold a = 1: Delta = 16 - 4 = 12 > 0
    # Exact flutter onset at a = 2: Delta = 16 - 16 = 0
    # Flutter instability at a = 3: Delta = 16 - 36 = -20 < 0!
    deltas = [(a, (k1 - k2)**2 + 4 * (c**2 - a**2)) for a in [Fraction(1), Fraction(2), Fraction(3)]]
    assert deltas == [(1, 12), (2, 0), (3, -20)]
    checks.append(f"flutter_discriminants={deltas}")

    # Divergence threshold: det(K) = k1*k2 - c^2 + a^2; at c=3, a=0, k1=5, k2=1 -> det = 5 - 9 = -4 < 0 (divergence!)
    det_div = k1 * k2 - Fraction(3)**2
    assert det_div == -4 < 0
    checks.append(f"divergence_det={det_div}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LIGHTSAIL_FLUTTER_DIVERGENCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
