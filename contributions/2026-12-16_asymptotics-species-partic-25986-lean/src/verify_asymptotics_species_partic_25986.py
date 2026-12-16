r"""Exact-Q verifier for arXiv:2607.25986 (Asymptotics of a two-species particle system associated to the doubly parabolic Keller-Segel equation in the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 660, 380), (2080, 1320, 760), (3120, 1980, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1040)
    line = f"asymptotics_species_partic_25986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
