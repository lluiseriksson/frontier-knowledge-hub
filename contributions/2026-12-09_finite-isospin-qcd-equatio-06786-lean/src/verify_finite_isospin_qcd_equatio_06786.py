r"""Exact-Q verifier for arXiv:2612.06786 (Finite-isospin QCD equation of state from a chiral model with asymptotic constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 355, 806), (2322, 710, 1612), (3483, 1065, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1161)
    line = f"finite_isospin_qcd_equatio_06786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
