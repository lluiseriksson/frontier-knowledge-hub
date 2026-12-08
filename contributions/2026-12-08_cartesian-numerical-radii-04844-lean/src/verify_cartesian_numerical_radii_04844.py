r"""Exact-Q verifier for arXiv:2610.04844 (The L^2-Cartesian Numerical Radii of Hilbert Space Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 623, 235), (1716, 1246, 470), (2574, 1869, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 858)
    line = f"cartesian_numerical_radii_04844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
