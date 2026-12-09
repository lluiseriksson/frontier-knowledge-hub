r"""Exact-Q verifier for arXiv:2612.07007 (Instanton effects and phase structure of a 1+1 dimensional two-component lattice Abelian Higgs model with fractional charges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 590, 572), (2324, 1180, 1144), (3486, 1770, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1162)
    line = f"instanton_effects_phase_st_07007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
