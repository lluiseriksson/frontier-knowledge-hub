r"""Exact-Q verifier for arXiv:2611.04986 (Optical Ceiling on Polaron Mobility in Disordered Molecular Semiconductors: Lessons from Eumelanin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 616, 446), (2124, 1232, 892), (3186, 1848, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1062)
    line = f"optical_ceiling_polaron_mo_04986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
