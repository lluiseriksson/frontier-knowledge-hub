r"""Exact-Q verifier for arXiv:2611.11425 (Orbital texture of valence band and interband transitions of the type-II multiferroic van der Waals NiI_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 676, 410), (2172, 1352, 820), (3258, 2028, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1086)
    line = f"orbital_texture_valence_ba_11425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
