"""Exact-Q audit for arXiv:2612.03608 (Catalin Pascu Moca, Ovidiu I. Patu, Balazs Dora):
Polarization-Driven Crossover of Spin-Transfer Statistics in the Infinite-U Hubbard Chain:
exact rational verification of single-spin Bernoulli domain-wall transfer cumulants at polarization p in [-1, 1]:
spin-up prob q = (1 + p)/2, spin-down prob 1 - q = (1 - p)/2 -> mean spin = p and per-particle
spin variance Var(s) = 1 - p^2 in [0, 1] (maximizing at unpolarized p == 0 -> Var = 1 non-Gaussian
fluctuation crossover, and vanishing at fully polarized |p| == 1 -> deterministic spin transfer!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for p in (Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)):
        qup = (1 + p) / 2
        qdn = (1 - p) / 2
        assert qup + qdn == Fraction(1)
        mean_s = qup * 1 + qdn * (-1)
        var_s = qup * ((1 - mean_s) ** 2) + qdn * ((-1 - mean_s) ** 2)
        assert mean_s == p and var_s == 1 - p * p
        assert Fraction(0) <= var_s <= Fraction(1)
    checks.append("infu_hubbard_spin:mean_var_exact=5/5,max_unpol=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("INFU_HUBBARD_SPIN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
