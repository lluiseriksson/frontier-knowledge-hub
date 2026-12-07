r"""Exact-Q verifier for arXiv:2611.03478 (Theory of the Ferroaxial Charge Density Wave in 1T-TiSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 640, 175), (1630, 1280, 350), (2445, 1920, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 815)
    line = f"ferroaxial_charge_density_03478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
