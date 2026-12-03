"""Exact-Q audit for arXiv:2612.02286 (Pulkit Joshi, Marek Sierka):
Real-Time TDDFT with the Skala Neural-Network Functional: Excitation Energies and Current-Density Correction:
exact rational verification of Dobson's gauge-invariant current-corrected kinetic energy density
tau_corr = tau - |j|^2 / (2 * rho) >= 0:
for a two-orbital system with amplitudes (a1, a2) and velocities (v1, v2),
rho = a1^2 + a2^2, j = a1^2*v1 + a2^2*v2, 2*tau = a1^2*v1^2 + a2^2*v2^2 =>
2*rho*tau - j^2 == (a1^2 * a2^2) * (v1 - v2)^2 >= 0 (exact Cauchy-Schwarz positivity, vanishing
uniquely when all orbitals share uniform velocity v1 == v2 -> exact Galilean/gauge invariance!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2-orbital current-corrected kinetic energy density check:
    cases = [
        (Fraction(1), Fraction(2), Fraction(3), Fraction(3)),   # uniform velocity -> tau_corr == 0 (gauge invariant!)
        (Fraction(1), Fraction(2), Fraction(1), Fraction(4)),   # sheared velocities -> tau_corr > 0!
        (Fraction(3, 2), Fraction(1, 2), Fraction(-2), Fraction(5)),
    ]
    for a1, a2, v1, v2 in cases:
        w1, w2 = a1 * a1, a2 * a2
        rho = w1 + w2
        j = w1 * v1 + w2 * v2
        two_tau = w1 * v1 * v1 + w2 * v2 * v2
        tau_corr = (two_tau - (j * j) / rho) / 2
        expected = (w1 * w2 * ((v1 - v2) ** 2)) / (2 * rho)
        assert tau_corr == expected >= 0
        # Exact velocity-shift (gauge boost v -> v + c) invariance of tau_corr!
        c = Fraction(7)
        j_b = w1 * (v1 + c) + w2 * (v2 + c)
        two_tau_b = w1 * ((v1 + c) ** 2) + w2 * ((v2 + c) ** 2)
        tau_corr_b = (two_tau_b - (j_b * j_b) / rho) / 2
        assert tau_corr_b == tau_corr
    checks.append("skala_rttddft_cur:tau_corr_pos=3/3,gauge_boost_inv=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SKALA_RTTDDFT_CUR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
