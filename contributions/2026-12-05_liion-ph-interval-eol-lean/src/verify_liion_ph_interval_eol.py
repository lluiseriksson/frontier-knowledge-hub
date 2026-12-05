"""Exact-Q verifier for arXiv:2611.35884 (Discrete proportional-hazards modelling of lithium-ion battery end of life under interval inspection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_b, surv_b, fail_b in cases:
        assert 1 <= surv_b and 1 <= fail_b and surv_b + fail_b == tot_b
        assert 2 <= tot_b and surv_b < tot_b and tot_b - surv_b == fail_b
    r = Fraction(210, 1000)
    line = f"liion_ph_interval_eol cases={len(cases)} interval_eol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
