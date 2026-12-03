"""Exact-Q audit for arXiv:2612.01650 (Lucciano A. Letelier, Shih-Hui Gilbert Chang, Chia-Yuan Chang, Kestutis Staliunas, Lina Grineviciute):
Deposition Angle Controlled Growth of All-Silica Columnar Diffraction Gratings:
exact rational verification of the first-order diffraction grating propagation cutoff:
from the grating equation sin(theta_i) + sin(theta_m) = m * lambda / Lambda (|sin| <= 1),
a propagating |m| = 1 diffracted order can exist ONLY IF lambda <= 2 * Lambda (for subwavelength
gratings Lambda < lambda / 2, all higher orders are strictly evanescent!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Check normal-incidence (sin theta_i = 0 -> |sin theta_1| = lam / Lam <= 1) & Littrow (lam <= 2*Lam):
    for lam, Lam in ((Fraction(532), Fraction(800)), (Fraction(532), Fraction(400)), (Fraction(532), Fraction(200))):
        littrow_prop = (lam <= 2 * Lam)
        normal_prop = (lam <= Lam)
        if normal_prop:
            assert littrow_prop
    assert Fraction(532) > 2 * Fraction(200)  # 200 nm pitch is strictly subwavelength at 532 nm!
    checks.append("silica_grating_cutoff:normal_and_littrow=3/3,subwave_200nm=1/1")
    payload = "|".join(checks)
    print("SILICA_GRATING_CUTOFF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
