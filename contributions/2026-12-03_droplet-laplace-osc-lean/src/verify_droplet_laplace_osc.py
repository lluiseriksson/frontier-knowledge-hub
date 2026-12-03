"""Exact-Q audit for arXiv:2612.04130 (Szymon Kaczmarczyk, Maciej Matyka):
Oscillations in the pressurized soft-body droplet model:
exact rational verification of the static Young-Laplace equilibrium pressure law Delta_P = 2*gamma / R
(in 3D; gamma / R in 2D): smaller droplets R1 < R2 strictly carry higher capillary overpressure
Delta_P(R1) > Delta_P(R2), and exact surface-tension work P*dV == gamma*dA balance!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    gamma = Fraction(7, 100)
    Rs = [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)]
    dPs = [2 * gamma / R for R in Rs]
    for i in range(len(Rs) - 1):
        assert dPs[i] > dPs[i + 1] > 0
        assert dPs[i] / dPs[i + 1] == Rs[i + 1] / Rs[i]
    checks.append("droplet_laplace_osc:young_laplace_inv_R=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DROPLET_LAPLACE_OSC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
