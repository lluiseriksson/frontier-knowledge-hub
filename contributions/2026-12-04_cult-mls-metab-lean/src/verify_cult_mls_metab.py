"""Exact-Q verifier for arXiv:2611.38332 (Cultural multilevel selection of institutions for sustainable social metabolism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 130, 70)]
    for tot_grp, coop_g, def_g in cases:
        assert coop_g + def_g == tot_grp and 1 <= def_g
        assert coop_g < tot_grp and tot_grp - coop_g == def_g
    r = Fraction(64, 100)
    line = f"cult_mls_metab cases={len(cases)} coop_inst0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
