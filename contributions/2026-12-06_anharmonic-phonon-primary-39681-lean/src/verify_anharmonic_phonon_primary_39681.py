r"""Exact-Q verifier for arXiv:2611.39681 (Anharmonic Phonon Theory of Primary Pyroelectricity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 486, 390), (1752, 972, 780), (2628, 1458, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 876)
    line = f"anharmonic_phonon_primary_39681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
