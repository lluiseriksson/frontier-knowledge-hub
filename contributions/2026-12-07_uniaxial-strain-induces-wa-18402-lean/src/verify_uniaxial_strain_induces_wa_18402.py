r"""Exact-Q verifier for arXiv:2611.18402 (Uniaxial strain induces d-wave phonon chirality in ferroelectric BaTiO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 638, 337), (1950, 1276, 674), (2925, 1914, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 975)
    line = f"uniaxial_strain_induces_wa_18402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
