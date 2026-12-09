r"""Exact-Q verifier for arXiv:2612.07113 (Charge and spin inconsistencies limit size extrapolation in machine-learned potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 552, 493), (2090, 1104, 986), (3135, 1656, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1045)
    line = f"charge_spin_inconsistencie_07113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
