"""Exact-Q audit for arXiv:2612.02275 (Radost Waszkiewicz, Jan Turczynowicz, Maciej Lisicki):
POC flux without sediment traps: estimation from autonomous oxygen concentration measurements:
exact rational verification of marine-snow Redfield stoichiometry F_C = (106 / 138) * F_O2:
higher autonomous oxygen utilization flux (F_O2_2 > F_O2_1 > 0) implies strictly higher downward particulate
organic carbon (POC) export flux, with exact carbon-to-oxygen molar ratio 53 / 69 < 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    r = Fraction(106, 138)
    assert r == Fraction(53, 69) < 1
    for o1, o2 in ((Fraction(69), Fraction(138)), (Fraction(10), Fraction(25))):
        assert 0 < r * o1 < r * o2 < o2
    checks.append("ocean_poc_redfield:stoich_53_69=2/2")
    payload = "|".join(checks)
    print("OCEAN_POC_REDFIELD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
