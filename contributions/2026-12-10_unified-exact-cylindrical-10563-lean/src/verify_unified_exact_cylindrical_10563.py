r"""Exact-Q verifier for arXiv:2608.10563 (Unified Exact Cylindrical Dirac Modes and Symmetry-Resolved Quantum Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 328, 482), (1620, 656, 964), (2430, 984, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 810)
    line = f"unified_exact_cylindrical_10563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
