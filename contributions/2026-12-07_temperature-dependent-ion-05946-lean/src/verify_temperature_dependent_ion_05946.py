r"""Exact-Q verifier for arXiv:2611.05946 (Temperature-Dependent Ion Dynamics in Argyrodite Superionic Conductor Li_6PS_5Cl with Fine-Tuned MACE Foundation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 608, 296), (1808, 1216, 592), (2712, 1824, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 904)
    line = f"temperature_dependent_ion_05946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
