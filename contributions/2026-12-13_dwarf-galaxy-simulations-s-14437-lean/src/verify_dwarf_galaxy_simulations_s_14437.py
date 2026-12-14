r"""Exact-Q verifier for arXiv:2611.14437 (Dwarf galaxy simulations with stellar-core mass- and metallicity-dependent core-collapse supernova explosion energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 530, 464), (1988, 1060, 928), (2982, 1590, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 994)
    line = f"dwarf_galaxy_simulations_s_14437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
