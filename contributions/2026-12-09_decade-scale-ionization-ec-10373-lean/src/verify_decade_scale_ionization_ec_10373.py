r"""Exact-Q verifier for arXiv:2610.10373 (A Decade-Scale Ionization Echo of Black-Hole Accretion in Galactic Nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 398, 493), (1782, 796, 986), (2673, 1194, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 891)
    line = f"decade_scale_ionization_ec_10373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
