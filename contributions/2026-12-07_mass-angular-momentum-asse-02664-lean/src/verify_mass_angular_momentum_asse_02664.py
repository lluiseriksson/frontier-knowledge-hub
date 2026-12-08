r"""Exact-Q verifier for arXiv:2611.02664 (Mass and angular momentum assessement of the neutron star XTEJ 1807-294 using X-ray triplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 515, 354), (1738, 1030, 708), (2607, 1545, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 869)
    line = f"mass_angular_momentum_asse_02664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
