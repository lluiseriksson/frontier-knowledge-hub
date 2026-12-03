"""Exact-Q audit for arXiv:2612.03719 (Klaas De Kinder, Amir Bahrami, Cedric D'Exelle, Christophe Caloz):
Scattering in Accelerated Space-Time-Modulation Systems:
exact rational verification of instantaneous co-moving Lorentz boost invariance of wave 4-vector (omega, k):
for subluminal velocity beta = v/c = 2*p*q / (q^2 + p^2) (rational boost with gamma = (q^2 + p^2)/(q^2 - p^2)),
the transformed (omega', k') = (gamma*(omega - beta*k), gamma*(k - beta*omega)) preserves the exact
Minkowski dispersion invariant omega'^2 - k'^2 == omega^2 - k^2 identically across every instantaneous frame!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact rational Lorentz boosts parametrized by beta = 2pq/(q^2+p^2), gamma = (q^2+p^2)/(q^2-p^2):
    # Verify exact gamma^2*(1 - beta^2) == 1 and omega'^2 - k'^2 == omega^2 - k^2!
    for p, q in ((1, 2), (1, 3), (2, 3), (2, 5)):
        beta = Fraction(2 * p * q, q * q + p * p)
        gamma = Fraction(q * q + p * p, q * q - p * p)
        assert gamma * gamma * (1 - beta * beta) == Fraction(1)
        for om, k in ((Fraction(5), Fraction(3)), (Fraction(7), Fraction(7)), (Fraction(4), Fraction(1))):
            omp = gamma * (om - beta * k)
            kp = gamma * (k - beta * om)
            assert omp * omp - kp * kp == om * om - k * k
    checks.append("accel_stm_lorentz:boost_norm=4/4,minkowski_4vec=12/12")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ACCEL_STM_LORENTZ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
