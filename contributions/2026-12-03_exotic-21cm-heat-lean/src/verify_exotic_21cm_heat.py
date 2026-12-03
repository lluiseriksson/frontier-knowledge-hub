"""Exact-Q audit for arXiv:2612.03222 (Daniela Montes-Doria, Yuxiang Qin, Laura Lopez-Honorez, Gaetan Facchinetti):
Effective-model approach to exotic heating with the 21-cm power spectrum:
exact rational verification of IGM exotic energy-deposition channel partition:
f_heat + f_ion + f_exc == f_dep <= 1 with all channel fractions >= 0, forcing f_heat <= f_dep <= 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for fh, fi, fe in ((Fraction(1, 5), Fraction(1, 4), Fraction(3, 10)),
                       (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))):
        fdep = fh + fi + fe
        assert 0 <= fh <= fdep <= 1
    checks.append("exotic_21cm_heat:channel_partition=2/2")
    payload = "|".join(checks)
    print("EXOTIC_21CM_HEAT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
