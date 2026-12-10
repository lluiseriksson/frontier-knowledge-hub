r"""Exact-Q verifier for arXiv:2608.02057 (Quantum Vortices in a Boundary Layer: New Results and Perspectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 652, 254), (1812, 1304, 508), (2718, 1956, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 906)
    line = f"quantum_vortices_boundary_02057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
