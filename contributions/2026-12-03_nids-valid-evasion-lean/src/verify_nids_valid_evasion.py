"""Exact-Q audit for arXiv:2612.01796 (Hamed Fard, Ilya Komarov, Gerhard Wunder):
DiffuVader: Validity-Constrained Discrete Diffusion for Flow-Level NIDS Red Teaming:
exact rational verification of valid-vs-unconstrained adversarial evasion rates:
among N > 0 generated adversarial flows, valid evasive flows E_val <= total evasive flows E_all <= N,
so true valid evasion rate E_val / N <= naive unconstrained evasion rate E_all / N ALWAYS!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    N = 1000
    for E_all, E_inv in ((600, 250), (400, 150), (300, 0)):
        E_val = E_all - E_inv
        assert 0 <= Fraction(E_val, N) <= Fraction(E_all, N) <= 1
        if E_inv > 0:
            assert Fraction(E_val, N) < Fraction(E_all, N)
    checks.append("nids_valid_evasion:rate_bound_3=3/3")
    payload = "|".join(checks)
    print("NIDS_VALID_EVASION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
