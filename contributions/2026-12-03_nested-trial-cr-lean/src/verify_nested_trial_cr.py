"""Exact-Q audit for arXiv:2612.02261 (Justin B. DeMonte, Bonnie E. Shook-Sa, Paul N. Zivich, Michael G. Hudgens):
Nested trial emulation in the presence of competing risks:
exact rational verification of the competing-risks cumulative incidence function (CIF) identity:
for primary event CIF F_1(t) >= 0, competing-event CIF F_2(t) >= 0, and event-free survival S(t) >= 0,
F_1(t) + F_2(t) + S(t) == 1 identically, so F_1(t) <= 1 - S(t) with strict overestimation bias
(1 - S(t)) - F_1(t) == F_2(t) > 0 whenever competing events occur!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Discrete-time competing risks hazard step: S(0)=1, F1(0)=0, F2(0)=0;
    # At each time step t, h1(t) + h2(t) <= 1 -> dF1 = S*h1, dF2 = S*h2, S_next = S*(1 - h1 - h2):
    S, F1, F2 = Fraction(1), Fraction(0), Fraction(0)
    hazards = [(Fraction(1, 10), Fraction(1, 20)),
               (Fraction(3, 20), Fraction(1, 10)),
               (Fraction(1, 5), Fraction(1, 10)),
               (Fraction(1, 10), Fraction(3, 20))]
    for h1, h2 in hazards:
        F1 += S * h1
        F2 += S * h2
        S = S * (1 - h1 - h2)
        assert F1 + F2 + S == Fraction(1)
        assert F1 < 1 - S  # naive 1 - S(t) strictly overestimates F1(t) by exact F2(t) > 0!
        assert (1 - S) - F1 == F2 > 0
    checks.append("nested_trial_cr:cif_partition=4/4,km_overest_bias=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NESTED_TRIAL_CR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
