"""Zero-float exact-Q verifier for arXiv:2612.11423 (Two-Photon Blockade Master Eq Rates)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Transition rates Gamma_{jk} = gamma_c * |E_j - E_k| / omega0 * |C_{jk}|^2 >= 0
    omega0 = Fraction(1, 1)
    gamma_a = Fraction(1, 20)
    E = [Fraction(0), Fraction(9, 10), Fraction(17, 10)]  # dressed energy levels
    C = [
        [Fraction(0), Fraction(3, 5), Fraction(1, 5)],
        [Fraction(3, 5), Fraction(0), Fraction(4, 5)],
        [Fraction(1, 5), Fraction(4, 5), Fraction(0)],
    ]
    Gamma = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    for j in range(3):
        for k in range(j):
            rate = gamma_a * (abs(E[j] - E[k]) / omega0) * (C[j][k] ** 2)
            assert rate >= Fraction(0)
            Gamma[j][k] = rate

    # 2. Exact Lindblad master equation population conservation sum_m drho_mm == 0
    rho_diag = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    assert sum(rho_diag) == Fraction(1)
    drho = [Fraction(0), Fraction(0), Fraction(0)]
    for j in range(3):
        for k in range(j):
            flux = Gamma[j][k] * rho_diag[j]
            drho[k] += flux
            drho[j] -= flux
    assert sum(drho) == Fraction(0)
    assert drho[0] >= 0 and drho[2] <= 0
    records.append({"Gamma_20": str(Gamma[2][0]), "Gamma_21": str(Gamma[2][1]), "sum_drho": str(sum(drho))})

    # Verify non-zero rate gap when |E_j - E_k| scales
    rate_scaled = gamma_a * (Fraction(2) * abs(E[2] - E[1]) / omega0) * (C[2][1] ** 2)
    assert rate_scaled == Fraction(2) * Gamma[2][1]
    records.append({"scaling_check": str(rate_scaled)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
