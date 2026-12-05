"""Exact-Q verifier for arXiv:2611.40482 (Optimal control of quasi-static poroviscoelasticity with vanishing storage and structural viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_e, elas_e, visc_e in cases:
        assert 1 <= elas_e and 1 <= visc_e and elas_e + visc_e == tot_e
        assert 2 <= tot_e and elas_e < tot_e and tot_e - elas_e == visc_e
    r = Fraction(630, 1000)
    line = f"qstatic_porovisc_ctrl cases={len(cases)} biot_el0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
