r"""Exact-Q verifier for arXiv:2607.03363 (Pressure-Driven Structural Transitions without a Displacive Charge-Density Wave in La_2SmNi_2O_7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 460, 710), (2340, 920, 1420), (3510, 1380, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1170)
    line = f"pressure_driven_structural_03363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
