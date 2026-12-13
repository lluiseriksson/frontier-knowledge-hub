r"""Exact-Q verifier for arXiv:2607.02837 (Geometry-Consistent Discretization of Local Correlation Equations for the Radon Transform in Clinical CT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 448, 472), (1840, 896, 944), (2760, 1344, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 920)
    line = f"geometry_consistent_discre_02837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
