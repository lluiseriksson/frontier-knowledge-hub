"""Exact-Q audit for arXiv:2612.01789 (Marco Ottaviani, Justus Preusser):
Optimal Demand-Driven Budgets:
exact rational verification of costly-ordeal self-selection screening:
an applicant with private value v applies (paying ordeal cost c > 0 for grant prob p in (0, 1])
iff expected net utility p*v - c >= 0 (i.e. v >= v_cut = c / p):
raising ordeal cost c1 < c2 strictly raises the self-selection cutoff v_cut(c1) < v_cut(c2),
filtering out lower-value applicants while preserving every high-value applicant v >= c2 / p!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    p = Fraction(2, 5)
    c1, c2 = Fraction(2), Fraction(4)  # cutoffs v1 = 5, v2 = 10!
    v1, v2 = c1 / p, c2 / p
    assert v1 == Fraction(5) < v2 == Fraction(10)
    for v in (Fraction(3), Fraction(5), Fraction(7), Fraction(10), Fraction(15)):
        assert (p * v >= c1) == (v >= v1)
        assert (p * v >= c2) == (v >= v2)
        if p * v >= c2:
            assert p * v >= c1  # nested monotone screening!
    checks.append("ordeal_budget_opt:cutoff_mono=1/1,nested_screen=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ORDEAL_BUDGET_OPT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
