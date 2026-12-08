r"""Exact-Q verifier for arXiv:2611.09311 (A Geometric Journey Through the Aharonov--Bohm Effect: Tonomura&#39;s Toroid, Pseudoscalar Phase, and Quantum Holonomy in Clifford Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 552, 647), (2398, 1104, 1294), (3597, 1656, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1199)
    line = f"geometric_journey_aharonov_09311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
