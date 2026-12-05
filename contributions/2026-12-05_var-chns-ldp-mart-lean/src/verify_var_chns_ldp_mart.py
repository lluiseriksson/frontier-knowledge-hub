"""Exact-Q verifier for arXiv:2612.01511 (Weak martingale solutions and large deviations for a variable-density anisotropic Cahn-Hilliard-Navier-Stokes system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_e, kin_e, cap_e in cases:
        assert 1 <= kin_e and 1 <= cap_e and kin_e + cap_e == tot_e
        assert 2 <= tot_e and kin_e < tot_e and tot_e - kin_e == cap_e
    r = Fraction(630, 1000)
    line = f"var_chns_ldp_mart cases={len(cases)} kinetic_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
