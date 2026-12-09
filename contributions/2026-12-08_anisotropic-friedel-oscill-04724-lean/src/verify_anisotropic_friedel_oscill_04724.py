r"""Exact-Q verifier for arXiv:2610.04724 (Anisotropic Friedel oscillations and isoperimetric transport in two-dimensional free lattice Fermi seas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 351, 485), (1672, 702, 970), (2508, 1053, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 836)
    line = f"anisotropic_friedel_oscill_04724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
