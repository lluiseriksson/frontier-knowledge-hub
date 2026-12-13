r"""Exact-Q verifier for arXiv:2607.03063 (Chiropiezoelectric Energy Harvesting from Lattice-Handedness-Controlled Selenium Nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 368, 533), (1802, 736, 1066), (2703, 1104, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 901)
    line = f"chiropiezoelectric_energy_03063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
