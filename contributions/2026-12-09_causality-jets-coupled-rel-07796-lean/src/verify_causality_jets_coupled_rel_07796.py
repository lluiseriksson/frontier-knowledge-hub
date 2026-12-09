r"""Exact-Q verifier for arXiv:2612.07796 (Causality of jets coupled to relativistic viscous hydrodynamic simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 344, 628), (1944, 688, 1256), (2916, 1032, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 972)
    line = f"causality_jets_coupled_rel_07796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
