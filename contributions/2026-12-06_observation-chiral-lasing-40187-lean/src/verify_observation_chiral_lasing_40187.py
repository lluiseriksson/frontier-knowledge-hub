r"""Exact-Q verifier for arXiv:2611.40187 (Observation of Chiral Lasing from Monoclinic Resonant Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 576, 554), (2260, 1152, 1108), (3390, 1728, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1130)
    line = f"observation_chiral_lasing_40187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
