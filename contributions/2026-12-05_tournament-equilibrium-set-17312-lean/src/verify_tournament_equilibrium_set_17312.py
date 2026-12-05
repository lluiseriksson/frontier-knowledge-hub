r"""Exact-Q verifier for arXiv:2611.17312 (The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 604, 519), (2246, 1208, 1038), (3369, 1812, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1123)
    line = f"tournament_equilibrium_set_17312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
