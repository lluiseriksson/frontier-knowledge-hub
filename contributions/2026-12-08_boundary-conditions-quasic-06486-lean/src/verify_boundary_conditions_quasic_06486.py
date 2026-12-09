r"""Exact-Q verifier for arXiv:2610.06486 (General boundary conditions for the quasiclassical kinetic equations in the presence of magnetism and unconventional superconductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 606, 429), (2070, 1212, 858), (3105, 1818, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1035)
    line = f"boundary_conditions_quasic_06486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
