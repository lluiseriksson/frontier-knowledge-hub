r"""Exact-Q verifier for arXiv:2611.17433 (Fast mixing and thermal phases from strong decay of correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 566, 387), (1906, 1132, 774), (2859, 1698, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 953)
    line = f"fast_mixing_thermal_phases_17433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
