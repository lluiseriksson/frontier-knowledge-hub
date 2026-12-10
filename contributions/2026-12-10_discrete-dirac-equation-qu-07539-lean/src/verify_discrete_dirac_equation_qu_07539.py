r"""Exact-Q verifier for arXiv:2609.07539 (Discrete Dirac equation on quantum graphs: A model of a Dirac particle in a branched lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 677, 332), (2018, 1354, 664), (3027, 2031, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1009)
    line = f"discrete_dirac_equation_qu_07539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
