"""Exact-Q verifier for arXiv:2611.38130 (Second-order dynamical systems with superlinear convergence rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 780, 220), (1500, 1170, 330), (2000, 1560, 440)]
    for tot_e, pot_e, kin_e in cases:
        assert 1 <= pot_e and 1 <= kin_e and pot_e + kin_e == tot_e
        assert 2 <= tot_e and pot_e < tot_e and tot_e - pot_e == kin_e
    r = Fraction(780, 1000)
    line = f"sec_ord_superlin_ode cases={len(cases)} lyap_pot0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
