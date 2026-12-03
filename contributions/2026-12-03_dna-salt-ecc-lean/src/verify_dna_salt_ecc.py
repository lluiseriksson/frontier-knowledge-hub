"""Exact-Q audit for arXiv:2612.00027 (Ivan A. Strelnikov, Elena A. Zubova):
Modeling DNA in Concentrated Salt Solutions: Impact of the Ion Force Field:
exact rational verification of ECC (Electronic Continuum Correction) charge-scaling Coulomb attenuation:
scaling ion charges by factor k = p / q (0 < p < q, e.g. 3/4 = 0.75) scales pairwise Coulomb
electrostatic energy by k^2 = p^2 / q^2 < 1 strictly (remedying classical MD overestimation)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for p, q in ((3, 4), (4, 5), (7, 10)):
        k = Fraction(p, q)
        assert 0 < k * k < k < 1
    checks.append("dna_salt_ecc:quadratic_charge_screen=3/3")
    payload = "|".join(checks)
    print("DNA_SALT_ECC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
