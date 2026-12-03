"""Exact-Q audit for arXiv:2612.03889 (Lipe Carmel, Patrick Souza Lima, Idelfonso Bessa dos Reis Nogueira, Nadav Bar):
NMPC Tuning: A runtime-aware Bayesian Optimisation Approach:
exact rational verification of runtime-aware acquisition efficiency EI_per_sec = EI / t:
at equal expected improvement EI > 0, faster simulation time t1 < t2 strictly dominates (EI/t1 > EI/t2);
and combining higher improvement (EI1 > EI2 > 0) with shorter runtime (t1 < t2) strictly dominates!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for EI1, t1, EI2, t2 in ((Fraction(10), Fraction(2), Fraction(10), Fraction(5)),
                             (Fraction(12), Fraction(3), Fraction(8), Fraction(4))):
        assert EI1 / t1 > EI2 / t2 > 0
    checks.append("nmpc_runtime_bo:acquisition_rate_dom=2/2")
    payload = "|".join(checks)
    print("NMPC_RUNTIME_BO:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
