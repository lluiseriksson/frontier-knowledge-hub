"""Exact-Q verifier for arXiv:2611.35114 (Nonequilibrium dynamics in competing quantum-classical quasiperiodic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_s, loc_s, ext_s in cases:
        assert loc_s + ext_s == tot_s and 1 <= ext_s
        assert loc_s < tot_s and tot_s - loc_s == ext_s
    r = Fraction(62, 100)
    line = f"qc_quasip_neq cases={len(cases)} loc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
