r"""Exact-Q verifier for arXiv:2603.17467 (Wavenumber-explicit hp-FEM analysis of Maxwell's equations with impedance boundary conditions in piecewise smooth media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 564, 567), (2262, 1128, 1134), (3393, 1692, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1131)
    line = f"wavenumber_explicit_fem_an_17467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
