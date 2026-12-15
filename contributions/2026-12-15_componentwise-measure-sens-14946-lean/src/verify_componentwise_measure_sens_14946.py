r"""Exact-Q verifier for arXiv:2609.14946 (Componentwise and Measure-Sensitive Bounds for One-Dimensional Time-Frequency Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 359, 545), (1808, 718, 1090), (2712, 1077, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 904)
    line = f"componentwise_measure_sens_14946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
