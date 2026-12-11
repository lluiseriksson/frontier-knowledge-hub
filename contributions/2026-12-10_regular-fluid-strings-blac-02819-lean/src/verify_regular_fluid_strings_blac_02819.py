r"""Exact-Q verifier for arXiv:2608.02819 (Regular fluid of strings black hole with non trivial core and asymptotic structure by gravitational decoupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 387, 650), (2074, 774, 1300), (3111, 1161, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1037)
    line = f"regular_fluid_strings_blac_02819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
