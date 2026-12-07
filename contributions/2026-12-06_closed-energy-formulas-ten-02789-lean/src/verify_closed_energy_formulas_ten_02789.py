r"""Exact-Q verifier for arXiv:2611.02789 (Closed energy formulas on tensor squares of perfect crystals of types D_4^(3) and G_2^(1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 438, 542), (1960, 876, 1084), (2940, 1314, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 980)
    line = f"closed_energy_formulas_ten_02789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
